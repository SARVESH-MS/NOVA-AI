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
