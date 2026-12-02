import os
import warnings
from dataclasses import dataclass
from typing import List, Tuple

from dotenv import load_dotenv
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.llms import Ollama
from langchain_community.vectorstores import Chroma

warnings.filterwarnings("ignore")

# Load environment variables
load_dotenv()

# --- Configuration ---
PERSIST_DIRECTORY = os.getenv("CHROMA_DB_PATH", "./chroma_db")
EMBEDDING_MODEL = "all-MiniLM-L6-v2"
LLM_MODEL = "llama3"
TOP_K = 5
SCORE_THRESHOLD = 1.5  # Lower is better; above this, we consider evidence insufficient

# --- Lazy Initialization ---
_embeddings = HuggingFaceEmbeddings(model_name=EMBEDDING_MODEL)
_vectorstore = Chroma(persist_directory=PERSIST_DIRECTORY, embedding_function=_embeddings)
_llm = Ollama(model=LLM_MODEL)


@dataclass
class Source:
    """Represents a retrieved source chunk."""
    title: str
    doc_id: str
    excerpt: str
    score: float


def _deduplicate_results(results):
    """Remove duplicate chunks based on their text content."""
    seen = set()
    unique_results = []
    for doc, score in results:
        if doc.page_content not in seen:
            seen.add(doc.page_content)
            unique_results.append((doc, score))
    return unique_results


def _build_prompt(context: str, question: str) -> str:
    """Build the strict prompt for the LLM."""
    return f"""You are a cybersecurity incident assistant. Answer the question using ONLY the provided context.
If the context does not contain the answer, say exactly "I don't know. The provided documents do not contain enough evidence."

Context:
{context}

Question: {question}
Answer:"""


def answer_question(question: str) -> Tuple[str, List[Source]]:
    """
    Answer a question using the RAG pipeline.

    Args:
        question: The user's question.

    Returns:
        A tuple of (answer, list_of_sources).
        If evidence is insufficient, answer is a refusal message and sources is empty.
    """
    # 1. Retrieve top-k chunks
    results = _vectorstore.similarity_search_with_score(question, k=TOP_K)

    # 2. Deduplicate results
    results = _deduplicate_results(results)

    # 3. Check if evidence is sufficient
    if not results or results[0][1] > SCORE_THRESHOLD:
        return "Insufficient evidence in the provided documents to answer this question.", []

    # 4. Build context from retrieved chunks
    context_text = "\n\n---\n\n".join(doc.page_content for doc, _score in results)

    # 5. Create strict prompt and generate answer
    prompt = _build_prompt(context_text, question)
    response = _llm.invoke(prompt)

    # 6. Format sources for output
    sources = [
        Source(
            title=doc.metadata["title"],
            doc_id=doc.metadata["doc_id"],
            excerpt=doc.page_content[:300].strip() + "...",
            score=round(score, 4),
        )
        for doc, score in results
    ]

    return response, sources


def _print_results(question: str, answer: str, sources: List[Source]) -> None:
    """Print the results of a single question in a formatted way."""
    print(f"❓ Question: {question}")
    print(f"💡 Answer: {answer}")

    if sources:
        print("📚 Sources:")
        for src in sources:
            print(f"   - {src.title} ({src.doc_id}) [Score: {src.score}]")
            print(f"     Excerpt: {src.excerpt}\n")
    else:
        print("📚 Sources: None (Insufficient evidence)\n")

    print("-" * 50)


if __name__ == "__main__":
    test_questions = [
        "What specific CVE vulnerability was exploited on the internet-facing Confluence server?",
        "What tool did the threat actor use to scan the network and enumerate SMB shares?",
        "What is the name of the proxy tool dropped as svhost.exe?",
        "What is the alternative name for the ValleyRAT backdoor mentioned in the report?",
        "What is the due date for remediation of CVE-2026-104935 according to CISA?",
        "What is the recommended firewall rule to block the APT29 malware?",  # Unanswerable
    ]

    print("=== BASELINE RAG TEST RESULTS ===\n")
    for q in test_questions:
        ans, srcs = answer_question(q)
        _print_results(q, ans, srcs)