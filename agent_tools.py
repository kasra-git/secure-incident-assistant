from typing import List, Optional
from langchain_core.tools import tool
from hybrid_retrieval import HybridRetriever
import json

# Initialize the retriever once (reuse from Task 3)
_retriever = HybridRetriever()

@tool
def search_knowledge_base(query: str) -> str:
    """
    Search the cybersecurity incident knowledge base for information relevant to the query.
    Returns the top 3 chunks with their document ID, title, and excerpt.
    Use this tool when you need to find information about CVEs, ransomware, malware, or incident reports.
    """
    results = _retriever.retrieve_with_rerank(query, top_k=3)
    
    if not results:
        return "No relevant documents found in the knowledge base."
    
    output = []
    for doc in results:
        output.append(
            f"[DOC_ID: {doc.metadata['doc_id']}]\n"
            f"Title: {doc.metadata['title']}\n"
            f"Excerpt: {doc.page_content[:500]}...\n"
        )
    return "\n---\n".join(output)


@tool
def get_document(doc_id: str) -> str:
    """
    Retrieve the full text of a specific document by its doc_id.
    Use this tool when you need more context from a document that was previously identified.
    Input should be a valid doc_id like 'dfir_001' or 'kev_005'.
    """
    # Read from the metadata to find the file path
    with open("data/metadata.json", "r") as f:
        metadata = json.load(f)
    
    for doc in metadata:
        if doc["doc_id"] == doc_id:
            try:
                with open(doc["file_path"], "r", encoding="utf-8") as f:
                    text = f.read()
                # Return first 2000 chars to avoid overwhelming the LLM
                return f"[DOC_ID: {doc_id}]\nTitle: {doc['title']}\n\n{text[:2000]}..."
            except FileNotFoundError:
                return f"File for {doc_id} not found."
    
    return f"Document with ID '{doc_id}' not found."