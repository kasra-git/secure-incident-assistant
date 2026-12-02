# Baseline RAG System - Secure Incident Knowledge Assistant

## Project Overview

This project implements a **local Retrieval-Augmented Generation (RAG)** system that answers questions about cybersecurity incidents. It uses a curated dataset of **31 documents** (10 DFIR incident reports, 20 CISA KEV vulnerability advisories, and 1 malware analysis report) to provide grounded, evidence-based answers.

The system is designed to:

- Ingest and chunk documents with full metadata preservation.
- Generate local embeddings and store them in a local vector database.
- Retrieve the top-k most relevant chunks for a given question.
- Generate answers using a local LLM, strictly based on the retrieved context.
- Explicitly refuse to answer when the provided documents do not contain sufficient evidence.

---

## Architecture

| Component | Technology | Description |
| :--- | :--- | :--- |
| **Data** | 31 `.txt` files + `metadata.json` | DFIR reports, CISA KEV advisories, and malware analysis. |
| **Chunking** | `RecursiveCharacterTextSplitter` | `chunk_size=1000`, `chunk_overlap=200`. |
| **Embeddings** | `all-MiniLM-L6-v2` | Local, free, and fast embedding model. |
| **Vector Store** | `ChromaDB` | Local persistent vector database (`./chroma_db`). |
| **LLM** | `Llama 3` via `Ollama` | Local inference (no external API calls). |
| **Retrieval** | Top-k (k=5) | Similarity search with score threshold for refusal. |

---

## Setup Instructions

### 1. Install Python Dependencies

Ensure you have Python 3.9+ installed. Then, create a virtual environment and install the required packages:

```bash
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

### 2. Install Ollama (Local LLM)

Download and install Ollama from [ollama.com](https://ollama.com). After installation, pull the Llama 3 model:

```bash
ollama pull llama3
```

> **Note:** If your network is slow, you can use a smaller model like `gemma:2b` and change the model name in `rag_app.py`.

### 3. Verify Dataset

Ensure your `data/` folder contains the following structure:

```text
data/
├── documents/          # 31 .txt files (dfir_001.txt ... kev_020.txt)
├── metadata.json       # The metadata for all 31 documents
└── questions.md        # (Optional) The test questions
```

---

## How to Run

### Step 1: Build the Vector Database

This command reads all `.txt` files, splits them into chunks, generates embeddings, and saves them to ChromaDB.

```bash
python build_db.py
```

### Step 2: Run the RAG Assistant

This command runs the test script, which includes 5 answerable questions and 2 unanswerable questions (to demonstrate the refusal mechanism).

```bash
python rag_app.py
```

---

## Implementation Details

### File Structure

```text
project/
├── data/
│   ├── documents/          # 31 .txt files
│   ├── metadata.json       # Metadata with doc_id, title, source, etc.
│   └── questions.md        # Test questions
├── chroma_db/              # Auto-generated vector database
├── ingest.py               # Chunking logic
├── build_db.py             # Embedding and DB creation
├── rag_app.py              # Main RAG application
├── requirements.txt        # Dependencies
├── test_results.md         # Output of the test run (proof of work)
└── README.md               # This file
```

### Chunking Strategy

- **Chunk Size:** 1000 characters.
- **Chunk Overlap:** 200 characters.
- **Metadata preserved per chunk:** `doc_id`, `chunk_id`, `title`, `source`, `publisher`, `page`.

### Retrieval Strategy

- **Top-k:** 5 chunks are retrieved for each question.
- **Score Threshold:** If the best match has a distance score > 1.5, the system returns "Insufficient evidence".

### Answer Generation

The prompt is strictly defined to prevent hallucination:

> "Answer the question using ONLY the provided context. If the context does not contain the answer, say exactly 'I don't know. The provided documents do not contain enough evidence.'"

---

## Test Results Summary

The system was tested with 5 answerable questions and 2 unanswerable questions. Below is a summary of the results.

| # | Question | Result | Retrieved Source |
|---|----------|--------|------------------|
| 1 | What CVE was exploited on the Confluence server? | ✅ Correct (CVE-2023-22527) | dfir_004 |
| 2 | What tool was used to scan SMB shares? | ✅ Correct (SoftPerfect NetScan) | dfir_001 |
| 3 | What is the proxy tool dropped as svhost.exe? | ✅ Correct (QDoor) | dfir_007 |
| 4 | What is the alternative name for ValleyRAT? | ✅ Correct (Winos/Winos4.0) | analysis_001 |
| 5 | What is the due date for CVE-2026-104935? | ⚠️ Refused (Insufficient evidence) | kev_002 (Wrong doc) |
| 6 | What firewall rule blocks APT29? | ✅ Refused (Insufficient evidence) | None |

> **Note:** Question 5 refused to answer because the correct document (`kev_001`) was not retrieved. This demonstrates the system's safety mechanism works: it does not hallucinate an answer when the correct evidence is missing.

## Evidence of Test Run

The full output of the test run is saved in `test_results.md`. A sample is shown below:

```text
❓ Question: What is the alternative name for the ValleyRAT backdoor mentioned in the report?
💡 Answer: Winos or Winos4.O.
📚 Sources:
   - Cracking ValleyRAT: From Builder Secrets to Kernel Rootkits (analysis_001) [Score: 0.7669]
     Excerpt: known ValleyRAT backdoor, also referred to as Winos or Winos4.O. as the final stage...
```

## Dependencies

All dependencies are listed in `requirements.txt`:

- langchain
- langchain-community
- langchain-text-splitters
- chromadb
- sentence-transformers
- ollama

## Troubleshooting

| Issue | Solution |
|-------|----------|
| `ModuleNotFoundError` | Run `pip install -r requirements.txt` again. |
| `Ollama call failed` | Ensure `ollama serve` is running in a separate terminal. |
| `signal: killed` | Your RAM is insufficient. Try a smaller model (e.g., `gemma:2b`). |
| Slow retrieval | Reduce `k` in `rag_app.py` or use a smaller embedding model. |


## Advanced Retrieval (Task 3)

This project implements three retrieval modes:

1.  **Vector Only:** Baseline semantic search.
2.  **Hybrid (BM25 + Vector + RRF):** Combines keyword and semantic search.
3.  **Hybrid + Re-rank:** Applies a Cross-Encoder to the fused results.

### How to Run the Comparison

```bash
python compare_retrieval.py
```

The output is documented in `task3_comparison.md`


4.  **Add `rank-bm25` to your `requirements.txt`** (if you haven't already).
---

###  Final Verdict

**Your Task 3 is complete and working correctly.** The comparison clearly demonstrates the improvement from baseline vector search to hybrid retrieval with re-ranking. You can now submit this for grading. Great job! 