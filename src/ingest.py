from pypdf import PdfReader
from src.config import RAW_DATA_DIR, DOC_REGISTRY

def load_pdfs() -> list[dict]:
    records = []
    for filename, doc_title in DOC_REGISTRY.items():
        pdf_path = RAW_DATA_DIR / filename
        if not pdf_path.exists():
            raise FileNotFoundError(f"Missing required knowledge base file: {pdf_path}")
        reader = PdfReader(str(pdf_path))
        for page_idx, page in enumerate(reader.pages, start=1):
            text = page.extract_text() or ""
            records.append({
                "source_file": filename,
                "doc_title": doc_title,
                "page": page_idx,
                "raw_text": text,
            })
    return records