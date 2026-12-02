import os
from pathlib import Path
from typing import Optional

from dotenv import load_dotenv
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import Chroma

from ingest import load_and_chunk_documents

# Load environment variables
load_dotenv()


def build_vector_database(
    embedding_model: str = "all-MiniLM-L6-v2",
) -> Optional[Chroma]:
    """
    Build a Chroma vector database from the chunked documents.

    Args:
        embedding_model: Name of the HuggingFace embedding model to use.

    Returns:
        The created Chroma vector store, or None if no documents were found.
    """
    persist_directory = os.getenv("CHROMA_DB_PATH", "./chroma_db")

    print("Loading and chunking documents...")
    documents = load_and_chunk_documents()

    if not documents:
        print("No documents found to index. Aborting.")
        return None

    print(f"Initializing embedding model ({embedding_model})...")
    embeddings = HuggingFaceEmbeddings(model_name=embedding_model)

    persist_path = Path(persist_directory)
    persist_path.mkdir(parents=True, exist_ok=True)

    print("Building Chroma vector database...")
    vectorstore = Chroma.from_documents(
        documents=documents,
        embedding=embeddings,
        persist_directory=str(persist_path),
    )

    print(f"Vector database successfully built and saved to '{persist_path}'.")
    return vectorstore


if __name__ == "__main__":
    build_vector_database()