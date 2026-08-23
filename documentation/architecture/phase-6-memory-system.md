# Phase 6: Local Memory System

Memory is stored only in the existing SQLite database. Before a local Ollama request, a bounded keyword match retrieves relevant non-sensitive memories and adds concise context to the system prompt. No raw SQLite records, passwords, tokens, secrets, or cloud services are used.
