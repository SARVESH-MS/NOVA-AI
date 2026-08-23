# AI Engine

Local AI capabilities isolated from the web API and user interface. The backend calls this module through explicit service interfaces.

Phase 5 adds `text_to_speech/`: local Piper synthesis and Windows WAV playback. Generated audio is temporary and removed after playback.

- `ollama/` — local LLM client, prompts, and structured-response handling.
- `speech_to_text/` — Whisper audio transcription integration.
- `text_to_speech/` — Piper speech synthesis integration.
- `orchestration/` — intent interpretation, planning, and safe tool-selection logic.
- `models/` — model metadata and local model configuration; not downloaded model weights.
- `tests/` — AI-engine tests using mocks or small local fixtures.
