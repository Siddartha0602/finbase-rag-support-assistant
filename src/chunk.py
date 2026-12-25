import json
from pathlib import Path
from src.config import PROCESSED_DIR
from src.preprocess import clean_text, detect_section

def build_chunks(pages: list[dict], chunk_size: int = 900, overlap: int = 150) -> list[dict]:
    chunks = []
    for rec in pages:
        cleaned = clean_text(rec["raw_text"])
        if not cleaned:
            continue
        section = detect_section(cleaned)
        is_faq = "FAQ Directory" in cleaned or bool(re_faq := False)
        start = 0
        idx = 0
        while start < len(cleaned):
            end = min(start + chunk_size, len(cleaned))
            piece = cleaned[start:end].strip()
            if piece:
                chunks.append({
                    "chunk_id": f"{rec['source_file']}::p{rec['page']}::c{idx}",
                    "text": piece,
                    "metadata": {
                        "source_file": rec["source_file"],
                        "doc_title": rec["doc_title"],
                        "page": rec["page"],
                        "section": section,
                        "is_faq": "Q0" in piece[:20] or "FAQ Directory" in piece,
                    },
                })
                idx += 1
            if end == len(cleaned):
                break
            start = max(0, end - overlap)
    return chunks

def save_manifest(chunks: list[dict], out_path: Path = PROCESSED_DIR / "chunks_manifest.json") -> None:
    out_path.parent.mkdir(parents=True, exist_ok=True)
    summary = {}
    for c in chunks:
        src = c["metadata"]["source_file"]
        summary[src] = summary.get(src, 0) + 1
    payload = {"total_chunks": len(chunks), "per_file": summary, "chunks": chunks}
    out_path.write_text(json.dumps(payload, indent=2), encoding="utf-8")