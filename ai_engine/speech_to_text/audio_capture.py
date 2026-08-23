"""Microphone recording and WAV normalization for local transcription."""

from __future__ import annotations

import logging
import wave
from pathlib import Path

from ai_engine.speech_to_text.models import VoiceCaptureError

logger = logging.getLogger(__name__)


class AudioCapture:
    """Records a bounded, mono 16-bit PCM WAV from a local input device."""

    def __init__(self, sample_rate: int, device: str | None = None) -> None:
        self._sample_rate = sample_rate
        self._device = device

    def capture(self, destination: Path, duration_seconds: float) -> None:
        """Capture audio locally. Imported lazily so API startup needs no audio hardware."""
        if duration_seconds <= 0:
            raise VoiceCaptureError("Recording duration must be greater than zero.")
        try:
            import numpy as np
            import sounddevice as sd
        except ImportError as error:
            raise VoiceCaptureError("Voice dependencies are not installed.") from error

        destination.parent.mkdir(parents=True, exist_ok=True)
        frame_count = int(self._sample_rate * duration_seconds)
        try:
            recording = sd.rec(
                frame_count,
                samplerate=self._sample_rate,
                channels=1,
                dtype="float32",
                device=self._device,
            )
            sd.wait()
            pcm = np.clip(recording, -1.0, 1.0)
            samples = (pcm * 32767).astype("<i2")
            with wave.open(str(destination), "wb") as wav_file:
                wav_file.setnchannels(1)
                wav_file.setsampwidth(2)
                wav_file.setframerate(self._sample_rate)
                wav_file.writeframes(samples.tobytes())
        except Exception as error:
            destination.unlink(missing_ok=True)
            logger.exception("Local microphone capture failed")
            raise VoiceCaptureError("Unable to capture audio from the selected microphone.") from error
