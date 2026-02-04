from sentence_transformers import SentenceTransformer
from .config import EMBED_MODEL

_model = None

def get_model() -> SentenceTransformer:
    global _model
    if _model is None:
        _model = SentenceTransformer(EMBED_MODEL)
    return _model

def encode(texts: list[str]):
    return get_model().encode(texts, normalize_embeddings=True)