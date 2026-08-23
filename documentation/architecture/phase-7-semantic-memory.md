# Phase 7: Semantic Memory

Semantic memories are embedded with the local `all-MiniLM-L6-v2` sentence-transformers model and saved as JSON vectors in the existing SQLite database. The model is loaded only from `data/models/embeddings/`; there is no online fallback. A bounded cosine-similarity result set is added to the local Ollama prompt.
