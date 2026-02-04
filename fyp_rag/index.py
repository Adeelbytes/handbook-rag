import json
import faiss
import numpy as np
from .config import FAISS_PATH, CHUNKS_PATH
from .models import Chunk
from .encoder import encode

def build_index(chunks: list[Chunk]):
    embeddings = encode([c.text for c in chunks])
    d = embeddings.shape[1] # 384 for all-MiniLM-L6-v2
    index = faiss.IndexFlatIP(d)  # cosine after normalisation
    index.add(np.asarray(embeddings.astype("float32")))

    faiss.write_index(index, str(FAISS_PATH))
    CHUNKS_PATH.write_text(json.dumps([c.model_dump() for c in chunks], indent=2))
    print(f"Saved {len(chunks)} chunks + FAISS index.")

def load_index():
    index = faiss.read_index(str(FAISS_PATH))
    chunks = [Chunk(**d) for d in json.loads(CHUNKS_PATH.read_text())]
    return index, chunks