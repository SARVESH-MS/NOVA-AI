"""Domain types for local NOVA voice transcription."""

from __future__ import annotations

from dataclasses import dataclass
from enum import StrEnum
from pathlib import Path


class VoiceSessionError(Exception):
    """Raised when a recording session cannot be used."""


class VoiceCaptureError(VoiceSessionError):
    """Raised when local microphone capture fails."""


class VoiceModelError(VoiceSessionError):
    """Raised when the local Whisper model cannot transcribe audio."""


class SessionState(StrEnum):
    RECORDING = "recording"
    READY = "ready"
    TRANSCRIBING = "transcribing"
    FAILED = "failed"
    TRANSCRIBED = "transcribed"


@dataclass(slots=True)
class RecordingSession:
    id: str
    audio_file: Path
    duration_seconds: float
    state: SessionState = SessionState.RECORDING
    error: str | None = None


@dataclass(frozen=True, slots=True)
class TranscriptionResult:
    session_id: str
    text: str
    language: str | None
    duration_seconds: float
    model: str
