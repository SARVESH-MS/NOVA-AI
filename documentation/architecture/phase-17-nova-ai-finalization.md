# Phase 17: NOVA AI Finalization and Production Readiness

## Local architecture

```text
Electron + React desktop UI
        ↓ local HTTP only
FastAPI application
        ↓
SQLite migrations and local AI engine modules
        ↓
Ollama / faster-whisper / Piper / local embedding models
```

SQLite migrations run before backend services are created. The backend exposes local-only APIs for chat, speech, memory, RAG, planning, and advisory agents. Agents produce stored data or bounded prompt context only; they have no execution path to browser automation, OS controls, shell commands, or automatic task/memory changes.

## Production safeguards

- Local Ollama host and bounded configuration validation.
- Ordered SQLite migrations; no external database.
- Item-count and character limits for dynamic prompts and retained chat history.
- Reversible local controls for reminders, preferences, feedback, and reasoning history.
- Backend error handling and Electron UI error feedback for local request failures.
