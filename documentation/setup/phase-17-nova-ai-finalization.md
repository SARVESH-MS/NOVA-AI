# Phase 17: Local Execution Guide

## Prerequisites

- Windows 11, Python 3.11+, Node.js 20+, and Ollama.
- For chat, run `ollama pull qwen2.5:3b`; Ollama must be available at `http://127.0.0.1:11434`.
- Voice features are optional: put local Whisper, Piper, and embedding models in the configured `data/models/` locations.

## Run locally

1. In `backend`, create/activate a virtual environment and install dependencies from `pyproject.toml`.
2. Start the API: `python -m uvicorn app.main:app --reload`.
3. In `frontend`, run `npm install`, then start its configured development/Electron script.

Copy `.env.example` to `.env` only for local overrides. `settings.json` has tracked defaults. Do not configure a remote Ollama URL.

## Verify

- Backend: `backend/.venv/Scripts/python.exe -m pytest -q`
- Frontend: `cd frontend; npm run build`
- Health: `http://127.0.0.1:8000/api/v1/health`
