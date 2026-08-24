"""Session-oriented local voice-to-text service with bounded temporary storage."""

from __future__ import annotations

import logging
import time
from concurrent.futures import Future, ThreadPoolExecutor
from pathlib import Path
from threading import RLock
from uuid import uuid4

from ai_engine.speech_to_text.audio_capture import AudioCapture
from ai_engine.speech_to_text.models import RecordingSession, SessionState, TranscriptionResult, VoiceSessionError
from ai_engine.speech_to_text.whisper_engine import WhisperEngine

logger = logging.getLogger(__name__)


class VoiceService:
    """Captures a local recording then returns text; it never executes a transcript."""

    def __init__(self, capture: AudioCapture, whisper: WhisperEngine, temporary_directory: Path, max_duration_seconds: float) -> None:
        self._capture = capture
        self._whisper = whisper
        self._temporary_directory = temporary_directory
        self._max_duration_seconds = max_duration_seconds
        self._sessions: dict[str, RecordingSession] = {}
        self._recordings: dict[str, Future[None]] = {}
        self._lock = RLock()
        self._executor = ThreadPoolExecutor(max_workers=1, thread_name_prefix="nova-voice")

    def start_recording(self, duration_seconds: float) -> RecordingSession:
        if not 0 < duration_seconds <= self._max_duration_seconds:
            raise VoiceSessionError(f"Recording duration must be between 0 and {self._max_duration_seconds:g} seconds.")
        session_id = str(uuid4())
        session = RecordingSession(session_id, self._temporary_directory / f"{session_id}.wav", duration_seconds)
        with self._lock:
            if any(not recording.done() for recording in self._recordings.values()):
                raise VoiceSessionError("Another local recording is already in progress.")
            self.cleanup_expired()
            self._sessions[session_id] = session
            self._recordings[session_id] = self._executor.submit(self._capture_recording, session)
        logger.info("Voice recording session started: %s", session_id)
        return session

    def transcribe(self, session_id: str) -> TranscriptionResult:
        with self._lock:
            session = self._sessions.get(session_id)
            recording = self._recordings.get(session_id)
        if session is None or recording is None:
            raise VoiceSessionError("Voice recording session was not found.")
        if not recording.done():
            raise VoiceSessionError("Voice recording is still in progress.")
        try:
            recording.result()
        except Exception as error:
            raise VoiceSessionError(session.error or "Voice recording failed.") from error
        if session.state is not SessionState.READY:
            raise VoiceSessionError(session.error or "Voice recording is not ready for transcription.")
        session.state = SessionState.TRANSCRIBING
        try:
            text, language = self._whisper.transcribe(session.audio_file)
            result = TranscriptionResult(session.id, text, language, session.duration_seconds, self._whisper.model_name)
            session.state = SessionState.TRANSCRIBED
            logger.info("Voice transcription completed: %s", session_id)
            return result
        except Exception:
            session.state = SessionState.FAILED
            logger.exception("Voice transcription session failed: %s", session_id)
            raise
        finally:
            # Voice recordings are transient. Never retain them as a permanent artifact.
            session.audio_file.unlink(missing_ok=True)
            with self._lock:
                self._recordings.pop(session_id, None)
                self._sessions.pop(session_id, None)

    def wait_until_ready(self, session_id: str, timeout_seconds: float | None = None) -> None:
        """Wait only for the bounded local capture future; never starts another recording."""
        with self._lock:
            recording = self._recordings.get(session_id)
        if recording is None:
            raise VoiceSessionError("Voice recording session was not found.")
        try:
            recording.result(timeout=timeout_seconds)
        except Exception as error:
            raise VoiceSessionError("Voice recording failed.") from error

    def cleanup_expired(self, max_age_seconds: float = 3_600) -> int:
        """Remove stale transient WAV files left by interrupted local sessions."""
        if not self._temporary_directory.exists():
            return 0
        cutoff = time.time() - max_age_seconds
        removed = 0
        for audio_file in self._temporary_directory.glob("*.wav"):
            if audio_file.stat().st_mtime < cutoff:
                audio_file.unlink(missing_ok=True)
                removed += 1
        return removed

    def shutdown(self) -> None:
        self._executor.shutdown(wait=False, cancel_futures=True)

    def _capture_recording(self, session: RecordingSession) -> None:
        try:
            self._capture.capture(session.audio_file, session.duration_seconds)
            session.state = SessionState.READY
            logger.info("Voice recording session ready: %s", session.id)
        except Exception as error:
            session.state = SessionState.FAILED
            session.error = str(error)
            session.audio_file.unlink(missing_ok=True)
            logger.exception("Voice recording session failed: %s", session.id)
            raise
