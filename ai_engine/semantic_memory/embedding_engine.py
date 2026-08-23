from pathlib import Path
from ai_engine.semantic_memory.errors import EmbeddingModelError
class EmbeddingEngine:
    def __init__(self, model_path: Path, model_name: str): self._path, self._name, self._model = model_path, model_name, None
    def embed(self, text: str) -> list[float]:
        try:
            from sentence_transformers import SentenceTransformer
            if self._model is None: self._model = SentenceTransformer(str(self._path / self._name), local_files_only=True)
            return self._model.encode(text, normalize_embeddings=True).tolist()
        except Exception as error: raise EmbeddingModelError("Local embedding model is unavailable.") from error
