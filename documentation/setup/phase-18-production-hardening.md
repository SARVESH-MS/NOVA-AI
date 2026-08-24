# Phase 18: Fresh Windows Setup

1. Install Python 3.12, Node.js 20, and Ollama; run `ollama pull qwen2.5:3b`.
2. Copy `.env.example` to `.env` only for local overrides. Keep `NOVA_HOST=127.0.0.1` and a local Ollama URL.
3. Run `./scripts/setup_models.ps1`; place licensed local models at its reported `data/models/` paths.
4. In `backend`, create a Python 3.12 virtual environment, install `.[dev]`, and start `python -m uvicorn app.main:app --reload`.
5. In `frontend`, run `npm install` and `npm run dev`. Build an installer using `npm run package`.

Before release, run `backend/.venv/Scripts/python.exe -m pytest -q` and `cd frontend; npm run build`.
