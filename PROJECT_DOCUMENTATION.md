# NOVA AI — Project Documentation

## Architecture

NOVA AI uses a local Electron desktop interface, a Python/FastAPI local service, a dedicated AI engine, a guarded desktop automation layer, and SQLite storage. The frontend communicates only with the local backend. The backend coordinates AI inference, memory, permissions, and automation requests.

### Desktop framework decision

Electron is the sole desktop application framework for NOVA AI. The user interface uses Electron with React, TypeScript, and Tailwind CSS.

The standardized core stack is Python/FastAPI for the backend; Ollama for local LLM inference; faster-whisper for speech recognition; Piper for text-to-speech; and SQLite for local persistence.

```text
Electron + React UI → FastAPI backend → AI engine / automation / SQLite
```

## Features completed

- Initial project module structure and documentation conventions.
- FastAPI local backend with configuration, logging, lifecycle management, error handling, and `/api/v1/health`.
- SQLite initialization with ordered, versioned SQL migrations.
- Electron + React + TypeScript + Tailwind desktop foundation.
- Local backend connection-status indicator.
- Security foundation: risk taxonomy, permission manager, policy engine, action validator, confirmation manager, and SQLite-backed audit logging.
- Phase 3 local AI brain: Ollama chat integration, SQLite conversation context, text-only orchestration, and an interactive Electron chat interface.

## Pending features

- Voice recognition integration.
- Piper text-to-speech integration.
- Persistent permission and confirmation user-interface flows.
- Permissioned Windows automation executor, which must use the existing security boundary.

## Setup instructions

See `documentation/setup/phase-1-foundation.md`. Copy `.env.example` to `.env` only when local overrides are needed; `settings.json` provides the tracked defaults. Environment variables beginning with `NOVA_` override the matching JSON setting.

## Running instructions

Run the FastAPI backend first, then start the Electron desktop application from a second terminal. The desktop interface polls the local `/api/v1/health` endpoint and shows its connection state. Detailed commands are in `documentation/setup/phase-1-foundation.md`.

For Phase 3, install Ollama locally and run `ollama pull qwen2.5:3b`. The fallback is `llama3.2:3b`. Full setup and API testing instructions are in `documentation/setup/phase-3-ai-brain.md`.

## Safety baseline

All future computer actions must pass through `backend/app/security/ActionValidator`. Medium and high-risk actions require explicit confirmation. Critical actions (CMD, PowerShell, registry, Windows settings, shutdown, and restart) are disabled in Phase 1. This foundation contains no action executor.

## Known limitations

- Permission decisions and pending confirmations are in-memory until their future UI and repository modules are implemented.
- No voice, automation, browser, file-management, or screen-vision capability is included.
- Chat requires a separately installed local Ollama server and downloaded model; no cloud fallback exists.
- Chat produces text only and cannot execute tools or computer actions.
