# Phase 3: AI Brain Architecture

The Phase 3 chat path is local and text-only:

```text
Electron + React → POST /api/v1/chat → ChatOrchestrator → local Ollama → text response
```

`ConversationService` stores user and assistant messages in SQLite, then supplies bounded history to `PromptBuilder`. The system prompt is versioned at `packages/prompts/system_prompt.txt`. `OllamaClient` accepts only a localhost HTTP endpoint and checks the configured local model before sending a chat request.

The FastAPI entry point adds the repository root to its import path at process start. This allows the existing root-level `ai_engine` and `packages` modules to remain independent of the backend folder while supporting the documented Uvicorn command.

The AI engine has no import or dependency on the automation package, action validator, browser controls, or desktop tools. It returns text only; no tool schema or execution path exists in this phase.
