from pathlib import Path

from ai_engine.text_to_speech.tts_service import TtsService


class FakeEngine:
    def synthesize(self, _text: str, destination: Path) -> float:
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_bytes(b"wav")
        return 1.25


class FakePlayer:
    def __init__(self) -> None:
        self.played: Path | None = None

    def play(self, audio_file: Path) -> None:
        self.played = audio_file


def test_speech_is_played_then_temporary_file_is_cleaned(tmp_path: Path) -> None:
    player = FakePlayer()
    result = TtsService(FakeEngine(), player, tmp_path, enabled=True).speak("Hello NOVA")

    assert result.duration_seconds == 1.25
    assert player.played == result.audio_file
    assert result.audio_file.exists() is False
