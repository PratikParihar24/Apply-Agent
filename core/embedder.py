import os
from config.settings import EMBEDDING_MODEL

# Suppress Hugging Face download checks and warnings
os.environ.setdefault("HF_HUB_DISABLE_SYMLINKS_WARNING", "1")

class Embedder:
    def __init__(self, model_name=EMBEDDING_MODEL):
        from sentence_transformers import SentenceTransformer
        # Try loading from local HuggingFace cache first for instantaneous startup (0.2s)
        try:
            self.model = SentenceTransformer(model_name, local_files_only=True)
        except Exception:
            # Fallback to standard download if not yet in cache
            self.model = SentenceTransformer(model_name)

    def embed_text(self, text: str) -> list[float]:
        """Embed a single text string."""
        embedding = self.model.encode(text)
        return embedding.tolist()

    def embed_batch(self, texts: list[str]) -> list[list[float]]:
        """Embed a batch of text strings."""
        embeddings = self.model.encode(texts)
        return embeddings.tolist()

# Lazy loading of default embedder
_default_embedder = None

def get_embedder():
    global _default_embedder
    if _default_embedder is None:
        print("Initializing SentenceTransformer model (lazy load)...")
        _default_embedder = Embedder()
    return _default_embedder

def embed_text(text: str) -> list[float]:
    return get_embedder().embed_text(text)

def embed_batch(texts: list[str]) -> list[list[float]]:
    return get_embedder().embed_batch(texts)
