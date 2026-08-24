# Phase 13: Local Proactive Assistant Agent

Explicitly user-created reminder events are stored in the existing SQLite database. An optional in-process scheduler evaluates deterministic local rules against those events, Phase 11 tasks, and Phase 12 conversation-session existence. It creates internal suggestions only; it does not send notifications, access the microphone, run commands, or perform any OS action.

When enabled, no more than the configured number of due suggestions are injected into the Ollama system prompt in a `<proactive suggestions>` block.
