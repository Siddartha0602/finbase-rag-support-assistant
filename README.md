# FinBase RAG Customer Support Assistant

An AI-powered FinTech customer support assistant built with **Retrieval-Augmented Generation (RAG)** to answer questions grounded in FinBase's official product policies and SOPs, with inline citations, explicit abstention for unsupported services, and automated evaluation.

## Knowledge Base

| File | Document | Code |
| :--- | :--- | :--- |
| `data/raw/sample_1.pdf` | FinBase Fixed Deposits & Wealth Products Master Guidelines | `FB-POL-FDW-2026-V3` |
| `data/raw/sample_2.pdf` | FinBase Payments, UPI & Refund Settlement SOP | `FB-SOP-PAY-2026-V4` |
| `data/raw/sample_3.pdf` | FinBase Credit Cards Comprehensive Handbook | `FB-POL-CC-2026-V5` |
| `data/raw/sample_4.pdf` | FinBase Digital Savings Accounts & Banking Operations Manual | `FB-POL-SAV-2026-V3` |

## Architecture

```text
PDFs (sample_1..4.pdf)
  → Ingestion (src/ingest.py)
  → Cleaning & Normalization (src/preprocess.py)
  → Section-Aware Chunking (src/chunk.py)
  → Embeddings (src/embeddings.py — BAAI/bge-small-en-v1.5)
  → Vector Store (src/vectorstore.py — ChromaDB)
  → Hybrid Retriever (src/retriever.py — BM25 + Dense Vector + RRF)
  → Grounded LLM Generation (src/generator.py — Gemini)
  → FastAPI Backend (src/api.py) + Streamlit UI (ui/app.py)
```

### Key Design Choices
* **Preprocessing:** Normalizes broken PDF currency glyphs, whitespace, and table delimiters; tags repeated FAQ entries (`is_faq`) so authoritative policy clauses are not drowned out during retrieval.
* **Chunking:** Section-aware splitting (`chunk_size=900`, `overlap=150`) preserving metadata (`source_file`, `doc_title`, `page`, `section`, `is_faq`).
* **Retrieval:** Hybrid **BM25 + Dense Vector** search fused with Reciprocal Rank Fusion (RRF) and optional `source_file` filtering.
* **Hallucination Mitigation:** Strict grounding prompt requiring exact document/section/page citations and explicit abstention when information is absent or explicitly excluded (e.g., cryptocurrency trading, agricultural property loans, intraday stock tips).

## Project Structure

```text
finbase-rag-assistant/
├── data/
│   ├── raw/                  # sample_1.pdf .. sample_4.pdf
│   ├── processed/            # chunks_manifest.json
│   └── index/                # persisted ChromaDB index (gitignored)
├── eval/
│   ├── golden_qa.json        # evaluation dataset
│   └── results/              # latest_eval.json
├── src/
│   ├── config.py
│   ├── ingest.py
│   ├── preprocess.py
│   ├── chunk.py
│   ├── embeddings.py
│   ├── vectorstore.py
│   ├── retriever.py
│   ├── generator.py
│   ├── evaluator.py
│   └── api.py
├── ui/
│   └── app.py
├── tests/
├── .env.example
├── requirements.txt
└── README.md
```

## Setup Instructions

```bash
# 1. Clone repository
git clone [https://github.com/Siddartha0602/finbase-rag-support-assistant.git](https://github.com/Siddartha0602/finbase-rag-support-assistant.git)
cd finbase-rag-support-assistant

# 2. Create & activate virtual environment (Windows PowerShell)
python -m venv .venv
.venv\Scripts\Activate.ps1

# 3. Install dependencies
pip install -r requirements.txt

# 4. Configure environment variables
copy .env.example .env
# Add your GEMINI_API_KEY in .env
```

## Environment Variables

| Variable | Description | Default |
| :--- | :--- | :--- |
| `GEMINI_API_KEY` | API key for Gemini LLM generation | *(required)* |
| `EMBEDDING_MODEL` | Sentence-Transformers embedding model | `BAAI/bge-small-en-v1.5` |
| `LLM_MODEL` | Gemini model used for grounded answers | `gemini-2.5-flash` |
| `CHROMA_DIR` | Local ChromaDB persistence path | `data/index` |
| `TOP_K` | Number of retrieved chunks passed to LLM | `5` |
| `LOG_LEVEL` | Logging verbosity | `INFO` |

## Running the Pipeline & App

```bash
# Build processed chunks manifest
python -c "from src.ingest import load_pdfs; from src.chunk import build_chunks, save_manifest; save_manifest(build_chunks(load_pdfs
