from dataclasses import dataclass
from pathlib import Path

from fastapi.testclient import TestClient

from ai_engine.text_to_speech.models import SpeechResult
from app.main import app


@dataclass
class FakeTtsService:
    text: str | None = None

    def speak(self, text: str) -> SpeechResult:
        self.text = text
        return SpeechResult(1.5, Path("temporary.wav"))


def test_tts_speaks_explicit_text_only() -> None:
    with TestClient(app) as client:
        service = FakeTtsService()
        app.state.tts_service = service
        response = client.post("/api/v1/tts/speak", json={"text": "Hello, I am NOVA"})

    assert response.status_code == 200
    assert response.json() == {"status": "success", "message": "Speech generated", "audio_generated": True, "duration": 1.5}
    assert service.text == "Hello, I am NOVA"


def test_tts_rejects_blank_text() -> None:
    with TestClient(app) as client:
        response = client.post("/api/v1/tts/speak", json={"text": " "})

    assert response.status_code == 422
