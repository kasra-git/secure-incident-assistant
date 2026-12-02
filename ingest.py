import json
import os
from pathlib import Path
from typing import List

from dotenv import load_dotenv
from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter

# Load environment variables
load_dotenv()


def load_and_chunk_documents() -> List[Document]:
    """
    Load documents referenced in metadata.json, split them into chunks,
    and return a list of LangChain Document objects with metadata attached.
    """
    metadata_path = os.getenv("DATASET_PATH", "data/metadata.json")
    metadata_file = Path(metadata_path)

    if not metadata_file.exists():
        raise FileNotFoundError(f"Metadata file not found: {metadata_path}")

    with metadata_file.open("r", encoding="utf-8") as f:
        metadata = json.load(f)

    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=200,
        length_function=len,
        add_start_index=True,
    )

    documents: List[Document] = []

    for doc in metadata:
        file_path = Path(doc["file_path"])
        if not file_path.exists():
            print(f"Warning: File not found {file_path}")
            continue

        text = file_path.read_text(encoding="utf-8")
        chunks = text_splitter.split_text(text)

        documents.extend(
            Document(
                page_content=chunk,
                metadata={
                    "doc_id": doc["doc_id"],
                    "chunk_id": f"{doc['doc_id']}_chunk_{i}",
                    "title": doc["title"],
                    "source": doc["source"],
                    "publisher": doc["publisher"],
                    "page": "N/A",
                },
            )
            for i, chunk in enumerate(chunks)
        )

    print(f"Successfully created {len(documents)} chunks from {len(metadata)} documents.")
    return documents


if __name__ == "__main__":
    load_and_chunk_documents()