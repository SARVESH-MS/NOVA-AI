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
- Phase 2 local voice recognition: bounded microphone capture, WAV normalization, faster-whisper transcription, validated voice API, and temporary-audio deletion after successful transcription.
- Phase 4 local voice AI integration: explicit microphone recording, speech-to-text, persisted text conversation context, and local Ollama text replies.
- Phase 5 local text-to-speech: explicitly triggered Piper synthesis, Windows speaker playback, and guaranteed temporary-WAV cleanup.
- Phase 6 local memory: SQLite-only saved memories, sensitive-data rejection, memory management APIs, and bounded prompt context.
- Phase 7 semantic memory: local sentence-transformer embeddings, SQLite vector storage, and bounded similarity retrieval.
- Phase 8 wake-word activation: explicit local-only in-memory listener control and bounded post-activation voice capture.
- Phase 9 local RAG knowledge base: local document extraction, SQLite chunk/vector storage, and bounded knowledge context for Ollama.
- Phase 10 local agent tools: permissioned calculator, time, memory, and knowledge tools without command execution.
- Phase 11 local task planning: SQLite tasks, priorities, completion tracking, and deterministic planning suggestions.
- Phase 12 local conversation context: bounded SQLite conversation-session retrieval for multi-turn prompts.
- Phase 13 local proactive assistant: user-created SQLite reminders, deterministic local checks, and bounded suggestion-only prompt context.
- Phase 14 local personalization: explicit user-controlled SQLite preferences and bounded response-style guidance.
- Phase 15 local self-learning: explicit reversible feedback, local validation, and bounded learned-behavior guidance.
- Phase 16 local knowledge reasoning: deterministic summaries of bounded local sources, stored for review without actions.
- Phase 17 finalization: migration/startup review, bounded prompt hardening, regression checks, and consolidated local execution documentation.
- Phase 18 production hardening: `.env` priority, offline model validation, bounded RAG uploads/reasoning retention, voice cleanup, tool-disable enforcement, release assets, CI, and Windows packaging.

## Pending features

- Voice input UI and persistent voice-session history (audio remains temporary only).
- Persistent permission and confirmation user-interface flows.
- Permissioned Windows automation executor, which must use the existing security boundary.

## Setup instructions

See `documentation/setup/phase-1-foundation.md`. Copy `.env.example` to `.env` only when local overrides are needed; `settings.json` provides the tracked defaults. Environment variables beginning with `NOVA_` override the matching JSON setting.

For the complete current local execution and verification guide, see `documentation/setup/phase-17-nova-ai-finalization.md`.

## Running instructions

Run the FastAPI backend first, then start the Electron desktop application from a second terminal. The desktop interface polls the local `/api/v1/health` endpoint and shows its connection state. Detailed commands are in `documentation/setup/phase-1-foundation.md`.

For Phase 3, install Ollama locally and run `ollama pull qwen2.5:3b`. The fallback is `llama3.2:3b`. Full setup and API testing instructions are in `documentation/setup/phase-3-ai-brain.md`.

For local voice-recognition installation and microphone testing, see `documentation/setup/phase-2-voice-recognition.md`. The default local Whisper model is `tiny.en`; set `NOVA_WHISPER_MODEL=base.en` to upgrade. Whisper files are stored in `data/models/whisper/`, while temporary recordings use `data/temp/audio/` and are deleted after successful transcription.

For voice AI conversation setup and testing, see `documentation/setup/phase-4-voice-ai-integration.md`.

For local Piper model placement and speaker-output testing, see `documentation/setup/phase-5-text-to-speech.md`.

## Safety baseline

All future computer actions must pass through `backend/app/security/ActionValidator`. Medium and high-risk actions require explicit confirmation. Critical actions (CMD, PowerShell, registry, Windows settings, shutdown, and restart) are disabled in Phase 1. This foundation contains no action executor.

## Known limitations

- Permission decisions and pending confirmations are in-memory until their future UI and repository modules are implemented.
- Chat requires a separately installed local Ollama server and downloaded model; no cloud fallback exists.
- Chat produces text only and cannot execute tools or computer actions.
- TTS requires manually placing a compatible local Piper ONNX voice model and its JSON configuration in `data/models/piper/`.
- Speaker output is manual only; wake words and background listening are not included.
- No automation, browser, file-management, or screen-vision capability is included.
