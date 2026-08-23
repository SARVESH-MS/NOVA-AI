from pathlib import Path
from time import sleep

from ai_engine.speech_to_text.models import SessionState
from ai_engine.speech_to_text.voice_service import VoiceService


class FakeCapture:
    def capture(self, destination: Path, _duration: float) -> None:
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_bytes(b"local wav fixture")


class FakeWhisper:
    model_name = "tiny.en"

    def transcribe(self, _audio_file: Path) -> tuple[str, str]:
        return "hello nova", "en"


def test_successful_transcription_deletes_temporary_audio(tmp_path: Path) -> None:
    service = VoiceService(FakeCapture(), FakeWhisper(), tmp_path, max_duration_seconds=10)
    session = service.start_recording(1)
    for _ in range(20):
        if session.state is SessionState.READY:
            break
        sleep(0.01)

    result = service.transcribe(session.id)

    assert result.text == "hello nova"
    assert result.language == "en"
    assert session.audio_file.exists() is False
    service.shutdown()


def test_recording_duration_is_bounded(tmp_path: Path) -> None:
    service = VoiceService(FakeCapture(), FakeWhisper(), tmp_path, max_duration_seconds=10)
    try:
        service.start_recording(11)
    except Exception as error:
        assert "between 0 and 10 seconds" in str(error)
    else:
        raise AssertionError("Expected invalid recording duration to be rejected")
    finally:
        service.shutdown()
