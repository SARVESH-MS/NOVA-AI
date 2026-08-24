"""Local faster-whisper adapter; no audio or text is sent to a remote service."""

from __future__ import annotations

import logging
from pathlib import Path

from ai_engine.speech_to_text.models import VoiceModelError

logger = logging.getLogger(__name__)


class WhisperEngine:
    """Lazily loads one local Whisper model and transcribes WAV files."""

    def __init__(self, model_name: str, model_directory: Path, compute_type: str = "int8") -> None:
        self._model_name = model_name
        self._model_directory = model_directory
        self._compute_type = compute_type
        self._model = None

    @property
    def model_name(self) -> str:
        return self._model_name

    def transcribe(self, audio_file: Path) -> tuple[str, str | None]:
        if not audio_file.is_file():
            raise VoiceModelError("The requested audio recording does not exist.")
        try:
            from faster_whisper import WhisperModel
        except ImportError as error:
            raise VoiceModelError("faster-whisper is not installed.") from error
        try:
            if self._model is None:
                if not self._model_directory.is_dir() or not any(self._model_directory.iterdir()):
                    raise VoiceModelError("Required local model missing. Run scripts/setup_models.ps1.")
                logger.info("Loading local Whisper model '%s'", self._model_name)
                self._model = WhisperModel(
                    self._model_name,
                    device="cpu",
                    compute_type=self._compute_type,
                    download_root=str(self._model_directory),
                    local_files_only=True,
                )
            segments, info = self._model.transcribe(str(audio_file), vad_filter=True)
            return "".join(segment.text for segment in segments).strip(), getattr(info, "language", None)
        except Exception as error:
            logger.exception("Local Whisper transcription failed")
            raise VoiceModelError("Unable to transcribe the local recording.") from error
