"""Local Piper model loading and WAV synthesis; no network inference is used."""

from __future__ import annotations

import wave
from pathlib import Path

from ai_engine.text_to_speech.models import TtsModelUnavailableError


class PiperEngine:
    """Loads one Piper ONNX voice from a local directory on first use."""

    def __init__(self, model_directory: Path, voice: str, sample_rate: int) -> None:
        self._model_directory = model_directory
        self._voice = voice
        self._sample_rate = sample_rate
        self._voice_model = None

    def synthesize(self, text: str, destination: Path) -> float:
        model_file = self._model_directory / f"{self._voice}.onnx"
        config_file = self._model_directory / f"{self._voice}.onnx.json"
        if not model_file.is_file() or not config_file.is_file():
            raise TtsModelUnavailableError(
                f"Local Piper voice '{self._voice}' is missing. Expected {model_file.name} and {config_file.name}."
            )
        try:
            from piper import PiperVoice
        except ImportError as error:
            raise TtsModelUnavailableError("Piper TTS is not installed.") from error
        if self._voice_model is None:
            self._voice_model = PiperVoice.load(str(model_file), config_path=str(config_file))
        destination.parent.mkdir(parents=True, exist_ok=True)
        with wave.open(str(destination), "wb") as wav_file:
            self._voice_model.synthesize_wav(text, wav_file)
        with wave.open(str(destination), "rb") as wav_file:
            return wav_file.getnframes() / wav_file.getframerate()
