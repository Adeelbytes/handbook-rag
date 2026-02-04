import re
import pdfplumber
from pathlib import Path
from .models import Chunk
from .config import CHUNK_SIZE, CHUNK_OVERLAP

HEADING_RE = re.compile(r"^\s*(\d+(\.\d+)*)\s+([A-Z].{0,80}?)\s*$", re.MULTILINE)

def extract_chunks(pdf_path: Path):
    chunks: list[Chunk] = []
    chunk_id = 0
    for page_no, page in enumerate(pdfplumber.open(pdf_path).pages, start=1):
        text = page.extract_text() or ""
        # very simple sliding window
        words = text.split()
        step = CHUNK_SIZE - CHUNK_OVERLAP
        for i in range(0, max(1, len(words) - CHUNK_OVERLAP), step):
            window = words[i : i + CHUNK_SIZE]
            section = _first_heading(" ".join(window))
            chunks.append(
                Chunk(
                    id=chunk_id,
                    text=" ".join(window),
                    page=page_no,
                    section_hint=section,
                )
            )
            chunk_id += 1
    return chunks

def _first_heading(text: str) -> str | None:
    m = HEADING_RE.search(text)
    return m.group(0).strip() if m else None