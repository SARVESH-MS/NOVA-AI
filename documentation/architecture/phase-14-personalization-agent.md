# Phase 14: Local Personalization Agent

Only preferences explicitly added through NOVA's local API or Electron UI are stored in SQLite. No conversation analysis, profiling, or inference creates preferences. Enabled, bounded keyword-relevant preferences are placed in a `<user preferences>` prompt block as style guidance only.

Secrets such as passwords, API keys, tokens, and private keys are rejected before storage.
