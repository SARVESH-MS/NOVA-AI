"""Typed contracts and errors for local text-to-speech."""

from dataclasses import dataclass
from pathlib import Path


class TtsError(Exception):
    """Base error for a local TTS failure."""


class TtsModelUnavailableError(TtsError):
    """The required local Piper model files are unavailable."""


class AudioPlaybackError(TtsError):
    """A generated local WAV file could not be played."""


@dataclass(frozen=True, slots=True)
class SpeechResult:
    duration_seconds: float
    audio_file: Path
