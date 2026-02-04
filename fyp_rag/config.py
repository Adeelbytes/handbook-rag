from pathlib import Path

ROOT       = Path(__file__).resolve().parents[1]
PDF_PATH   = ROOT / "data" / "handbook.pdf"
INDEX_DIR  = ROOT / ".index"
FAISS_PATH = INDEX_DIR / "faiss.index"
CHUNKS_PATH= INDEX_DIR / "chunks.json"

EMBED_MODEL = "all-MiniLM-L6-v2"
CHUNK_SIZE  = 350
CHUNK_OVERLAP = int(CHUNK_SIZE * 0.30)
TOP_K       = 5
SIM_THRESHOLD = 0.25

INDEX_DIR.mkdir(exist_ok=True)