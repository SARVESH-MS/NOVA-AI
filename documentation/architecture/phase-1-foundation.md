# Phase 1: Foundation Architecture

## Standardized stack

NOVA AI uses Electron as its only desktop application framework. Its renderer uses React, TypeScript, and Tailwind CSS; its local backend uses Python and FastAPI. Future AI and speech modules will use Ollama, faster-whisper, and Piper, with SQLite as local storage.

The Electron renderer is a React/TypeScript application. It calls the FastAPI backend only through `http://127.0.0.1:8000/api/v1`. Electron has context isolation enabled, Node integration disabled, and a minimal preload bridge.

FastAPI owns runtime configuration, logging, initialization, and health reporting. At startup it applies ordered SQL migrations from `database/migrations` to the configured SQLite file. Future domain modules must reach persistence through backend services/repositories rather than directly from the frontend.

Before any future action executor is called, its request must pass through the backend security boundary: permission manager → policy engine → action validator → confirmation flow (when required) → audit logger. Phase 1 intentionally provides no executor.
