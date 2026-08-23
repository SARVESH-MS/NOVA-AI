# Phase 2: Voice Recognition Architecture

NOVA voice recognition is local-only speech-to-text. It has no connection to the LLM, security action executor, desktop automation, browser automation, or file-management modules.

```text
Local microphone → AudioCapture → temporary 16 kHz mono WAV
                 → WhisperEngine (faster-whisper, local model) → VoiceService → FastAPI response text
```

`POST /api/v1/voice/start` validates a bounded recording duration and begins an isolated recording session. `POST /api/v1/voice/transcribe` validates the session identifier and returns only transcript text and non-sensitive metadata. Both endpoints are logged through the existing backend logger.

The default model is `tiny.en`. Set `NOVA_WHISPER_MODEL=base.en` or update `settings.json` to use the larger local English model. Model files are placed in `data/models/whisper/`; temporary microphone WAV files use `data/temp/audio/` and are deleted after successful transcription. Initial model acquisition may require an internet connection, but model inference and audio transcription remain local.
