import numpy as np
from .index import load_index
from .encoder import encode
from .config import TOP_K, SIM_THRESHOLD

class Retriever:
    def __init__(self):
        self.index, self.chunks = load_index()

    def retrieve(self, query: str):
        qvec = encode([query])
        scores, ids = self.index.search(np.asarray(qvec.astype("float32")), k=TOP_K)
        out = []
        for score, idx in zip(scores[0], ids[0]):
            if score < SIM_THRESHOLD:
                continue
            chunk = self.chunks[idx]
            out.append((chunk, float(score)))
        return out