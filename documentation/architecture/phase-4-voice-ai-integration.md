# Phase 4: Voice AI Integration

Phase 4 combines existing local capabilities without adding an execution path:

```text
Microphone → VoiceService → faster-whisper transcript → ChatOrchestrator → local Ollama → text response
```

The frontend explicitly starts a bounded recording through the existing `/voice/start` endpoint. After recording is complete, it calls `POST /api/v1/voice-chat` with the session ID. `VoiceChatService` obtains the transcript, deletes temporary audio through the existing voice service, then passes only the transcript string to the existing chat orchestrator.

The service has no dependency on `automation/`, no tool registry, and no action execution interface. Conversation history is stored by the existing `ConversationService` exactly as for typed chat.
