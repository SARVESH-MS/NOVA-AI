from dataclasses import dataclass

from fastapi.testclient import TestClient

from ai_engine.orchestration.models import ChatResult
from app.main import app


@dataclass
class FakeChatOrchestrator:
    received_message: str | None = None

    def respond(self, message: str, _conversation_id: str | None = None) -> ChatResult:
        self.received_message = message
        return ChatResult("conversation-1", "Hello from local NOVA.", "qwen2.5:3b")


def test_chat_returns_text_from_the_local_orchestrator() -> None:
    with TestClient(app) as client:
        fake = FakeChatOrchestrator()
        app.state.chat_orchestrator = fake
        response = client.post("/api/v1/chat", json={"message": "Hello NOVA"})

    assert response.status_code == 200
    assert response.json() == {"response": "Hello from local NOVA.", "conversation_id": "conversation-1", "model": "qwen2.5:3b"}
    assert fake.received_message == "Hello NOVA"


def test_chat_rejects_blank_text() -> None:
    with TestClient(app) as client:
        response = client.post("/api/v1/chat", json={"message": "   "})

    assert response.status_code == 422
