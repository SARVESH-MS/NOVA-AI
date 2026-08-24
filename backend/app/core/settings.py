"""Application configuration loaded from settings.json and NOVA_* variables."""

from __future__ import annotations

import json
import os
from urllib.parse import urlparse
from functools import lru_cache
from pathlib import Path
from typing import Any

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict
from dotenv import dotenv_values


PROJECT_ROOT = Path(__file__).resolve().parents[3]
SETTINGS_FILE = PROJECT_ROOT / "settings.json"
ENV_FILE = PROJECT_ROOT / ".env"


class Settings(BaseSettings):
    """Validated runtime settings for the local NOVA service."""

    model_config = SettingsConfigDict(env_prefix="NOVA_", extra="ignore")

    app_name: str = "NOVA AI"
    app_env: str = "development"
    host: str = "127.0.0.1"
    port: int = Field(default=8000, ge=1, le=65535)
    log_level: str = "INFO"
    database_path: Path = Path("data/nova.db")
    cors_origins: list[str] = ["http://localhost:5173"]
    ollama_base_url: str = "http://127.0.0.1:11434"
    ollama_model: str = "qwen2.5:3b"
    ollama_timeout_seconds: float = Field(default=120, gt=0, le=600)
    ollama_context_tokens: int = Field(default=2048, ge=512, le=8192)
    chat_history_messages: int = Field(default=12, ge=1, le=50)
    whisper_model: str = "tiny.en"
    whisper_models_path: Path = Path("data/models/whisper")
    voice_temp_audio_path: Path = Path("data/temp/audio")
    voice_max_duration_seconds: float = Field(default=30, gt=0, le=300)
    voice_sample_rate: int = Field(default=16000, ge=8000, le=48000)
    voice_input_device: str | None = None
    tts_enabled: bool = True
    tts_engine: str = "piper"
    tts_model_path: Path = Path("data/models/piper")
    tts_voice: str = "en_US-lessac-medium"
    tts_sample_rate: int = Field(default=22050, ge=8000, le=48000)
    tts_temp_path: Path = Path("data/temp/audio")
    memory_enabled: bool = True
    memory_max_items: int = Field(default=100, ge=1, le=1000)
    semantic_memory_enabled: bool = True
    embedding_model: str = "all-MiniLM-L6-v2"
    max_semantic_memories: int = Field(default=5, ge=1, le=20)
    embedding_path: Path = Path("data/models/embeddings")
    wake_word_enabled: bool = True
    wake_word: str = "nova"
    wake_word_timeout_seconds: int = Field(default=30, ge=5, le=300)
    wake_word_model_path: Path = Path("data/models/wake_word/nova.tflite")
    rag_enabled: bool = True
    rag_max_results: int = Field(default=5, ge=1, le=20)
    rag_chunk_size: int = Field(default=800, ge=100, le=4000)
    rag_storage_path: Path = Path("data/rag")
    agent_tools_enabled: bool = True
    task_planner_enabled: bool = True
    conversation_context_enabled: bool = True
    max_context_messages: int = Field(default=12,ge=1,le=50)
    proactive_agent_enabled: bool = False
    max_proactive_suggestions: int = Field(default=3, ge=1, le=10)
    personalization_enabled: bool = True
    max_user_preferences: int = Field(default=10, ge=1, le=50)
    self_learning_enabled: bool = True
    max_learned_preferences: int = Field(default=10, ge=1, le=50)
    reasoning_agent_enabled: bool = True
    max_reasoning_context: int = Field(default=5, ge=1, le=20)
    reasoning_history_max_items: int = Field(default=500, ge=10, le=10_000)
    rag_max_upload_bytes: int = Field(default=10_485_760, ge=1_024, le=104_857_600)
    rag_max_pdf_pages: int = Field(default=100, ge=1, le=2_000)
    rag_extraction_timeout_seconds: float = Field(default=20, gt=0, le=120)

    @property
    def database_file(self) -> Path:
        """Return an absolute location for the local SQLite database."""
        return self.database_path if self.database_path.is_absolute() else PROJECT_ROOT / self.database_path

    def project_path(self, configured_path: Path) -> Path:
        """Resolve a configured local path against the repository root."""
        return configured_path if configured_path.is_absolute() else PROJECT_ROOT / configured_path


def _read_json_settings() -> dict[str, Any]:
    if not SETTINGS_FILE.exists():
        return {}
    try:
        loaded = json.loads(SETTINGS_FILE.read_text(encoding="utf-8"))
    except json.JSONDecodeError as error:
        raise RuntimeError(f"Invalid JSON in {SETTINGS_FILE}") from error
    if not isinstance(loaded, dict):
        raise RuntimeError(f"{SETTINGS_FILE} must contain a JSON object")
    return loaded


def _environment_overrides() -> dict[str, str]:
    fields = Settings.model_fields
    overrides = {
        name: os.environ[f"NOVA_{name.upper()}"]
        for name in fields
        if f"NOVA_{name.upper()}" in os.environ
    }
    if "cors_origins" in overrides:
        overrides["cors_origins"] = [
            origin.strip() for origin in overrides["cors_origins"].split(",") if origin.strip()
        ]
    return overrides


def _dotenv_overrides() -> dict[str, str]:
    if not ENV_FILE.exists():
        return {}
    loaded = dotenv_values(ENV_FILE)
    overrides = {name: value for name in Settings.model_fields if (value := loaded.get(f"NOVA_{name.upper()}")) is not None}
    if "cors_origins" in overrides:
        overrides["cors_origins"] = [origin.strip() for origin in overrides["cors_origins"].split(",") if origin.strip()]
    return overrides


@lru_cache
def get_settings() -> Settings:
    """Load settings once; environment variables override settings.json."""
    values = _read_json_settings()
    values.update(_dotenv_overrides())
    values.update(_environment_overrides())
    settings = Settings(**values)
    parsed_url = urlparse(settings.ollama_base_url)
    if parsed_url.scheme != "http" or parsed_url.hostname not in {"127.0.0.1", "localhost", "::1"}:
        raise RuntimeError("NOVA_OLLAMA_BASE_URL must target a local HTTP Ollama server.")
    if settings.host not in {"127.0.0.1", "localhost", "::1"}:
        raise RuntimeError("NOVA_HOST must bind to a local interface.")
    return settings
