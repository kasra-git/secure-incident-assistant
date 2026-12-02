import warnings
from hybrid_retrieval import HybridRetriever

warnings.filterwarnings("ignore")

def print_results(title, results):
    print(f"\n--- {title} ---")
    if not results:
        print("No results found.")
        return
    for i, doc in enumerate(results, 1):
        print(f"{i}. [{doc.metadata['doc_id']}] {doc.metadata['title']}")
        print(f"   Excerpt: {doc.page_content[:150]}...")

if __name__ == "__main__":
    retriever = HybridRetriever()

    # Choose 3 questions from your Task 1 questions.md
    questions = [
        "What specific CVE vulnerability was exploited on the internet-facing Confluence server?",
        "What is the name of the proxy tool dropped as svhost.exe?",
        "What tool did the threat actor use to scan the network and enumerate SMB shares?",
    ]

    for q in questions:
        print(f"\n{'='*60}")
        print(f"QUESTION: {q}")
        print(f"{'='*60}")

        # 1. Vector Only (Baseline)
        vector_results = retriever._vector_search(q, k=5)
        print_results("Vector Only (Baseline)", vector_results)

        # 2. Hybrid (BM25 + Vector + RRF)
        hybrid_results = retriever.retrieve_hybrid(q, top_k=5)
        print_results("Hybrid (BM25 + Vector + RRF)", hybrid_results)

        # 3. Hybrid + Re-rank
        reranked_results = retriever.retrieve_with_rerank(q, top_k=5)
        print_results("Hybrid + Cross-Encoder Re-rank", reranked_results)