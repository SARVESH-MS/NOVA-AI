# Phase 9: Local RAG Setup

Install updated backend dependencies with `pip install -e ".[dev]"`. Ensure the existing local embedding model is placed under `data/models/embeddings/all-MiniLM-L6-v2/`. The Knowledge API supports `.txt`, `.md`, and text-based `.pdf` files. RAG chunks and metadata are stored in the existing SQLite database; no external vector database is used.
