"""Local TTS lifecycle: synthesize, play, then remove temporary WAV audio."""

from __future__ import annotations

import logging
from pathlib import Path
from uuid import uuid4

from ai_engine.text_to_speech.models import SpeechResult

logger = logging.getLogger(__name__)


class TtsService:
    """Produces local speaker output only after an explicit API/UI request."""

    def __init__(self, engine, player, temporary_directory: Path, enabled: bool) -> None:
        self._engine = engine
        self._player = player
        self._temporary_directory = temporary_directory
        self._enabled = enabled

    def speak(self, text: str) -> SpeechResult:
        if not self._enabled:
            raise ValueError("Text-to-speech is disabled in local NOVA settings.")
        if not text.strip():
            raise ValueError("Text-to-speech text cannot be blank.")
        audio_file = self._temporary_directory / f"tts-{uuid4()}.wav"
        try:
            duration = self._engine.synthesize(text, audio_file)
            self._player.play(audio_file)
            logger.info("Local speech playback completed")
            return SpeechResult(duration, audio_file)
        finally:
            audio_file.unlink(missing_ok=True)
