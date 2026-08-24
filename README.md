# NOVA AI

NOVA AI is a privacy-focused Windows desktop assistant. It is designed to run its language, speech, and automation capabilities locally.

## Standardized technology stack

- **Desktop application:** Electron only
- **Frontend:** React, TypeScript, Tailwind CSS
- **Backend:** Python and FastAPI
- **AI:** Ollama (local), faster-whisper, and Piper
- **Database:** SQLite

Electron is the only supported desktop framework in this project.

## Project modules

- `frontend/` — React, TypeScript, Electron, and Tailwind CSS desktop user interface.
- `backend/` — FastAPI service that exposes NOVA's local application API.
- `ai_engine/` — Ollama, Whisper, Piper, and agent-orchestration integrations.
- `automation/` — guarded Windows desktop automation and screen-vision capabilities.
- `database/` — SQLite schema, migrations, and data-access layer.
- `documentation/` — maintained project architecture, setup, security, and decisions.

See [PROJECT_DOCUMENTATION.md](PROJECT_DOCUMENTATION.md) for the current architecture and roadmap. For Phase 1 setup, see [the foundation guide](documentation/setup/phase-1-foundation.md).

## Production-ready local capabilities

- Local Ollama chat with bounded conversation context, memory, semantic memory, and document RAG.
- Optional local faster-whisper input, Piper speech output, and user-enabled wake-word listening.
- Local-only task planning, reminders, personalization, explicit self-learning feedback, and reasoning suggestions.
- SQLite persistence with versioned migrations and user-controlled removal/disable controls.

NOVA's agent modules provide suggestions only. They do not execute shell commands, control the operating system or browser, modify files, or use cloud services.

## Installation and running

Install Python 3.11+, Node.js 20+, and Ollama. Download a local model with `ollama pull qwen2.5:3b`. In `backend`, install the Python dependencies and run `python -m uvicorn app.main:app --reload`. In `frontend`, run `npm install` followed by the configured Electron development script.

Use `.env.example` only for local overrides; `settings.json` supplies defaults. Full instructions are in [the Phase 17 local execution guide](documentation/setup/phase-17-nova-ai-finalization.md).

## Verification

```powershell
cd backend; .\.venv\Scripts\python.exe -m pytest -q
cd ..\frontend; npm run build
```

## Production setup

NOVA requires Python 3.12+, Node.js 20+, and local Ollama (`ollama pull qwen2.5:3b`). Configuration priority is system environment variables, then `.env`, then `settings.json`, then defaults. Run `./scripts/setup_models.ps1` before enabling voice, RAG, semantic memory, or wake-word capabilities; the script creates/checks model folders but never downloads models.

Start the backend from `backend` with `python -m uvicorn app.main:app --reload`, then run `npm install` and `npm run dev` from `frontend`. Create a Windows installer with `npm run package`. Troubleshoot missing local models using the script output; keep Ollama and the API bound to `127.0.0.1`.
