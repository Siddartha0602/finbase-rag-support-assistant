import re

def clean_text(text: str) -> str:
    text = re.sub(r"[ \t]+", " ", text)
    text = re.sub(r"\n{3,}", "\n\n", text)
    # Normalize common extraction artifacts in currency/table cells
    text = text.replace("■", "₹")
    text = re.sub(r"\s*\|\s*", " | ", text)
    return text.strip()

def detect_section(text: str) -> str:
    match = re.search(r"(Section\s+[A-Z0-9\-]+(?:\s*:\s*[^\n]+)?)", text)
    return match.group(1).strip() if match else "General"