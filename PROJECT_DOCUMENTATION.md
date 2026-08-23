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
- SQLite initialization with transactional, versioned SQL migrations.
- Electron + React + TypeScript + Tailwind desktop foundation.
- Local backend connection-status indicator and placeholder chat interface.

## Pending features

- Chat interaction and conversation persistence.
- Ollama local LLM integration.
- Whisper speech-to-text integration.
- Piper text-to-speech integration.
- SQLite schema and migrations.
- Permissioned Windows automation.

## Setup instructions

See `documentation/setup/phase-1-foundation.md`. Copy `.env.example` to `.env` only when local overrides are needed; `settings.json` provides the tracked defaults. Environment variables beginning with `NOVA_` override the matching JSON setting.

## Safety baseline

Automation will be locally executed and permission-gated. Destructive actions, external submissions, downloads, and system configuration changes must require explicit user confirmation.
