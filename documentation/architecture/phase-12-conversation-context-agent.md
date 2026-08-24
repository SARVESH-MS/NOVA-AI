# Phase 12: Local Conversation Context

NOVA stores sessions and turns in its existing SQLite database. Before local Ollama chat, only bounded recent/relevant turns are injected under `<previous conversation>`; full database history is never placed in prompts.
