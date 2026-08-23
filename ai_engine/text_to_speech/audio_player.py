"""Safe, blocking local WAV playback for Windows."""

from __future__ import annotations

import logging
import sys
from pathlib import Path

from ai_engine.text_to_speech.models import AudioPlaybackError

logger = logging.getLogger(__name__)


class AudioPlayer:
    """Plays local WAV files only; it never uploads or streams audio."""

    def play(self, audio_file: Path) -> None:
        if not audio_file.is_file():
            raise AudioPlaybackError("Generated speech audio was not found.")
        if sys.platform != "win32":
            raise AudioPlaybackError("Local audio playback is currently supported on Windows only.")
        try:
            import winsound

            winsound.PlaySound(str(audio_file), winsound.SND_FILENAME)
        except RuntimeError as error:
            logger.exception("Local WAV playback failed")
            raise AudioPlaybackError("Unable to play local speech audio.") from error
