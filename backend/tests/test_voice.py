from dataclasses import dataclass
from pathlib import Path

from fastapi.testclient import TestClient

from ai_engine.speech_to_text.models import RecordingSession, TranscriptionResult
from app.main import app


@dataclass
class FakeVoiceService:
    started_duration: float | None = None

    def start_recording(self, duration: float) -> RecordingSession:
        self.started_duration = duration
        return RecordingSession("voice-session-1", audio_file=Path("not-used.wav"), duration_seconds=duration)

    def transcribe(self, session_id: str) -> TranscriptionResult:
        return TranscriptionResult(session_id, "local test transcript", "en", 5, "tiny.en")

    def shutdown(self) -> None:
        pass


def test_voice_routes_return_text_only() -> None:
    with TestClient(app) as client:
        service = FakeVoiceService()
        app.state.voice_service = service
        start = client.post("/api/v1/voice/start", json={"duration_seconds": 5})
        transcribe = client.post("/api/v1/voice/transcribe", json={"session_id": "voice-session-1"})

    assert start.status_code == 201
    assert start.json() == {"session_id": "voice-session-1", "status": "recording", "duration_seconds": 5.0}
    assert transcribe.status_code == 200
    assert transcribe.json() == {
        "session_id": "voice-session-1", "text": "local test transcript", "language": "en", "model": "tiny.en", "audio_deleted": True,
    }
