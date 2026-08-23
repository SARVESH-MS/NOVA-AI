from dataclasses import dataclass

from fastapi.testclient import TestClient

from ai_engine.orchestration.models import ChatResult
from ai_engine.speech_to_text.models import TranscriptionResult
from app.main import app


@dataclass
class FakeVoiceChatService:
    def respond(self, session_id: str, conversation_id: str | None = None):
        assert session_id == "voice-session-1"
        assert conversation_id == "conversation-1"
        return (
            TranscriptionResult(session_id, "Hello NOVA", "en", 5, "tiny.en"),
            ChatResult("conversation-1", "Hello from local NOVA.", "qwen2.5:3b"),
        )

    def shutdown(self) -> None:
        pass


def test_voice_chat_returns_transcript_and_local_text_reply() -> None:
    with TestClient(app) as client:
        app.state.voice_chat_service = FakeVoiceChatService()
        response = client.post("/api/v1/voice-chat", json={"session_id": "voice-session-1", "conversation_id": "conversation-1"})

    assert response.status_code == 200
    assert response.json() == {
        "transcription": "Hello NOVA", "response": "Hello from local NOVA.",
        "conversation_id": "conversation-1", "speech_model": "tiny.en",
        "chat_model": "qwen2.5:3b", "audio_deleted": True,
    }
