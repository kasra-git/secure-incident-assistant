import os
from typing import List, Tuple

from langchain_community.vectorstores import Chroma
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_core.documents import Document
from rank_bm25 import BM25Okapi
from sentence_transformers import CrossEncoder

from ingest import load_and_chunk_documents


class HybridRetriever:
    def __init__(self, persist_directory: str = "./chroma_db"):
        # 1. Load the chunks (same ones used for the vector DB)
        self.documents = load_and_chunk_documents()
        self.texts = [doc.page_content for doc in self.documents]

        # 2. Initialize BM25 (keyword search)
        tokenized_corpus = [text.lower().split() for text in self.texts]
        self.bm25 = BM25Okapi(tokenized_corpus)

        # 3. Initialize Vector Store (semantic search)
        self.embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")
        self.vectorstore = Chroma(
            persist_directory=persist_directory,
            embedding_function=self.embeddings,
        )

        # 4. Initialize Cross-Encoder Re-ranker
        # This is a small, fast model perfect for re-ranking
        self.reranker = CrossEncoder("cross-encoder/ms-marco-MiniLM-L-6-v2")

    def _bm25_search(self, query: str, k: int = 5) -> List[Document]:
        """Search using BM25 and return top-k Document objects."""
        tokenized_query = query.lower().split()
        # Get indices and scores
        scores = self.bm25.get_scores(tokenized_query)
        # Get top-k indices
        top_indices = sorted(range(len(scores)), key=lambda i: scores[i], reverse=True)[:k]
        return [self.documents[i] for i in top_indices if scores[i] > 0]

    def _vector_search(self, query: str, k: int = 5) -> List[Document]:
        """Search using Vector similarity."""
        results = self.vectorstore.similarity_search(query, k=k)
        return results

    @staticmethod
    def _reciprocal_rank_fusion(
        results_lists: List[List[Document]], k: int = 60
    ) -> List[Document]:
        """
        Combine multiple ranked lists using RRF.
        RRF score = sum(1 / (k + rank)) for each list where the doc appears.
        """
        rrf_scores = {}
        doc_map = {}

        for results in results_lists:
            for rank, doc in enumerate(results):
                # Use a unique identifier for the document (doc_id + chunk_id)
                doc_key = (doc.metadata.get("doc_id"), doc.metadata.get("chunk_id"))
                if doc_key not in rrf_scores:
                    rrf_scores[doc_key] = 0.0
                    doc_map[doc_key] = doc
                rrf_scores[doc_key] += 1.0 / (k + rank + 1)  # +1 because rank starts at 0

        # Sort by RRF score descending
        sorted_keys = sorted(rrf_scores.keys(), key=lambda x: rrf_scores[x], reverse=True)
        return [doc_map[key] for key in sorted_keys]

    def retrieve_hybrid(self, query: str, top_k: int = 5) -> List[Document]:
        """BM25 + Vector + RRF."""
        bm25_results = self._bm25_search(query, k=top_k * 2)
        vector_results = self._vector_search(query, k=top_k * 2)
        fused = self._reciprocal_rank_fusion([bm25_results, vector_results])
        return fused[:top_k]

    def retrieve_with_rerank(self, query: str, top_k: int = 5) -> List[Document]:
        """BM25 + Vector + RRF + Cross-Encoder Re-ranking."""
        # 1. Get a larger candidate pool from hybrid search
        candidates = self.retrieve_hybrid(query, top_k=top_k * 3)
        
        if not candidates:
            return []

        # 2. Re-rank with Cross-Encoder
        pairs = [[query, doc.page_content] for doc in candidates]
        scores = self.reranker.predict(pairs)

        # 3. Sort by Cross-Encoder score
        ranked_indices = sorted(range(len(scores)), key=lambda i: scores[i], reverse=True)
        return [candidates[i] for i in ranked_indices[:top_k]]