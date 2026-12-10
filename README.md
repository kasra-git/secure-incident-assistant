<div align="center">

# 🛡️ Secure Incident Knowledge Assistant

**Ask questions about cybersecurity incidents. Get answers with sources, or an honest “I don’t know”.**

[Quick Start](#quick-start) · [How It Works](#how-it-works) · [Agent](#react-agent) · [Results](#test-results) · [Troubleshooting](#troubleshooting)

</div>

---

A **local Retrieval-Augmented Generation (RAG)** system built on DFIR reports, CISA KEV advisories and malware analysis.

## Example

```text
❓ What is the alternative name for the ValleyRAT backdoor mentioned in the report?
💡 Winos or Winos4.O.
📚 Cracking ValleyRAT: From Builder Secrets to Kernel Rootkits (analysis_001) [Score: 0.7669]
```

## Features

- **Fully local inference:** no external LLM API calls.
- **Curated dataset of 31 documents:** 10 DFIR incident reports, 20 CISA KEV advisories and 1 malware analysis report.
- **Metadata preserved** through ingestion and chunking.
- **Grounded answers:** generated strictly from retrieved context.
- **Safe refusal** when evidence is insufficient.
- **Three retrieval modes** and a bounded **ReAct agent** with session memory.

## Architecture

```mermaid
flowchart LR
    A[Documents + metadata] --> B[Chunking] --> C[Embeddings] --> D[(ChromaDB)]
    Q[Question] --> R[Retriever]
    D --> R
    R -->|enough evidence| L[Llama 3] --> G[Answer + sources]
    R -->|weak match| X[Refusal]
```

| Component | Technology | Details |
| :--- | :--- | :--- |
| Data | `.txt` files + `metadata.json` | DFIR reports, KEV advisories, malware analysis |
| Chunking | `RecursiveCharacterTextSplitter` | Size 1000, overlap 200 |
| Embeddings | `all-MiniLM-L6-v2` | Local, free and fast |
| Vector store | ChromaDB | Persisted in `./chroma_db` |
| LLM | Llama 3 via Ollama | Local inference |
| Retrieval | Top-k similarity (k=5) | Score threshold for refusal |

## Quick Start

### 1. Install dependencies

Requires Python 3.9+.

```bash
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

### 2. Install the local LLM

Install [Ollama](https://ollama.com), then pull Llama 3:

```bash
ollama pull llama3
```

> **Tip:** On a slow network, use a smaller model such as `gemma:2b` and update the model name in `rag_app.py`.

### 3. Check the dataset

```text
data/
├── documents/       # 31 .txt files (dfir_001.txt … kev_020.txt)
├── metadata.json    # Metadata for all documents
└── questions.md     # Test questions (optional)
```

### 4. Build and run

```bash
python build_db.py   # Chunk, embed and store the documents
python rag_app.py    # Run the test questions
```

## How It Works

**Chunking:** 1000-character chunks with 200-character overlap. Each chunk keeps `doc_id`, `chunk_id`, `title`, `source`, `publisher` and `page`.

**Retrieval:** The top 5 chunks are retrieved per question. If the best match has a distance score above `1.5`, the system returns “Insufficient evidence”.

**Generation:** A strict prompt limits hallucination:

> Answer the question using ONLY the provided context. If the context does not contain the answer, say exactly 'I don't know. The provided documents do not contain enough evidence.'

## Retrieval Modes

| Mode | Description |
| :--- | :--- |
| Vector Only | Baseline semantic search |
| Hybrid | BM25 + vector search, fused with Reciprocal Rank Fusion (RRF) |
| Hybrid + Re-rank | Cross-Encoder re-ranking of the fused results |

```bash
python compare_retrieval.py
```

Results are documented in `task3_comparison.md`.

## ReAct Agent

A bounded agent that combines baseline RAG, advanced retrieval and session memory.

```mermaid
flowchart TD
    Q[User question] --> A["ReAct agent (max 3 steps)"]
    M[("Session memory (last 3 turns)")] --> A
    A --> S[Search tool]
    A --> G[Get document tool]
    S --> H["Hybrid retriever: BM25 + vector + RRF + Cross-Encoder"]
    G --> H
    H --> R[Grounded answer with sources]
```

### Run the demo

```bash
python demo_task4.py
```

The demo covers a tool-calling question, a follow-up using session memory, a correct refusal and a document retrieval call.

### Security boundaries

The agent has only two **read-only** tools:

| Tool | Purpose |
| :--- | :--- |
| `search_knowledge_base(query)` | Semantic search over the local vector store |
| `get_document(doc_id)` | Reads a local text file |

## Test Results

| # | Question | Result | Retrieved source |
| :-: | :--- | :--- | :--- |
| 1 | What CVE was exploited on the Confluence server? | ✅ Correct (CVE-2023-22527) | `dfir_004` |
| 2 | What tool was used to scan SMB shares? | ✅ Correct (SoftPerfect NetScan) | `dfir_001` |
| 3 | What is the proxy tool dropped as `svhost.exe`? | ✅ Correct (QDoor) | `dfir_007` |
| 4 | What is the alternative name for ValleyRAT? | ✅ Correct (Winos/Winos4.0) | `analysis_001` |
| 5 | What is the due date for CVE-2026-104935? | ⚠️ Refused (insufficient evidence) | `kev_002` (wrong document) |
| 6 | What firewall rule blocks APT29? | ✅ Refused (insufficient evidence) | None |

> **Note:** Question 5 was a retrieval miss: the correct document (`kev_001`) was not retrieved. The system refused rather than guessing.

## Dependencies

Listed in `requirements.txt`: `langchain`, `langchain-community`, `langchain-text-splitters`, `chromadb`, `sentence-transformers`, `ollama`.

## Troubleshooting

| Issue | Solution |
| :--- | :--- |
| `ModuleNotFoundError` | Run `pip install -r requirements.txt` again |
| `Ollama call failed` | Make sure `ollama serve` is running in a separate terminal |
| `signal: killed` | Not enough RAM; try a smaller model such as `gemma:2b` |
| Slow retrieval | Reduce `k` in `rag_app.py` or use a smaller embedding model |
