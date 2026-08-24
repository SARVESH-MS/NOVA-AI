# Phase 15: Local Self-Learning Agent

NOVA stores only explicit feedback in SQLite. It never learns from unlabelled conversations or changes its personality automatically. Enabled feedback is matched locally and included as bounded `<learned preferences>` guidance for Ollama; it cannot modify feedback data.
