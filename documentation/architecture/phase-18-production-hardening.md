# Phase 18: Production Hardening

NOVA remains local-only. Configuration resolves in this order: system environment variables, `.env`, `settings.json`, then defaults. The backend rejects remote Ollama endpoints and non-local bind addresses.

All local models use `data/models/{piper,whisper,embeddings,wake_word}`. Missing models are diagnosed locally; no runtime model download is permitted. Voice WAV files are transient, stale files are removed at startup, and reasoning history is bounded.

RAG upload handling limits file size, PDF page count, and processing time. Agent tools honor their global enabled flag; agents remain non-executing suggestion/data components.
