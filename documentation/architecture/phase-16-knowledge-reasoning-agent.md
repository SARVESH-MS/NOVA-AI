# Phase 16: Local Knowledge Reasoning Agent

The reasoning agent deterministically combines bounded local RAG chunks, pending tasks, conversation-session availability, explicit personalization, and explicit feedback. Its result is a suggestion summary stored in SQLite and optionally injected into `<reasoning_context>` for local Ollama. It cannot write to source modules, create tasks, or execute actions.
