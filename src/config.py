from pathlib import Path
import os
from dotenv import load_dotenv

load_dotenv()

BASE_DIR = Path(__file__).resolve().parent.parent
RAW_DATA_DIR = BASE_DIR / "data" / "raw"
PROCESSED_DIR = BASE_DIR / "data" / "processed"
CHROMA_DIR = BASE_DIR / os.getenv("CHROMA_DIR", "data/index")
EVAL_DIR = BASE_DIR / "eval"

DOC_REGISTRY = {
    "sample_1.pdf": "FinBase Fixed Deposits & Wealth Products Master Guidelines (FB-POL-FDW-2026-V3)",
    "sample_2.pdf": "FinBase Payments, UPI & Refund Settlement SOP (FB-SOP-PAY-2026-V4)",
    "sample_3.pdf": "FinBase Credit Cards Comprehensive Handbook (FB-POL-CC-2026-V5)",
    "sample_4.pdf": "FinBase Digital Savings Accounts & Banking Operations Manual (FB-POL-SAV-2026-V3)",
}

EMBEDDING_MODEL = os.getenv("EMBEDDING_MODEL", "BAAI/bge-small-en-v1.5")
LLM_MODEL = os.getenv("LLM_MODEL", "gemini-2.5-flash")
TOP_K = int(os.getenv("TOP_K", "5"))