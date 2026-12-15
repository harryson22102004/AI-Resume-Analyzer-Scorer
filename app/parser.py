from io import BytesIO
from pathlib import Path

def extract_text(content: bytes, filename: str) -> str:
    suffix = Path(filename).suffix.lower()
    if suffix == ".txt":
        text = content.decode("utf-8", errors="replace")
    elif suffix == ".pdf":
        from pypdf import PdfReader
        text = "\n".join(page.extract_text() or "" for page in PdfReader(BytesIO(content)).pages)
    elif suffix == ".docx":
        from docx import Document
        doc = Document(BytesIO(content))
        text = "\n".join(p.text for p in doc.paragraphs)
    else:
        raise ValueError("Supported formats: PDF, DOCX, TXT")
    if not text.strip():
        raise ValueError("No readable text found in the uploaded resume")
    return text
