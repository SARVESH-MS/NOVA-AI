"""Application configuration loaded from settings.json and NOVA_* variables."""

from __future__ import annotations

import json
import os
from functools import lru_cache
from pathlib import Path
from typing import Any

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


PROJECT_ROOT = Path(__file__).resolve().parents[3]
SETTINGS_FILE = PROJECT_ROOT / "settings.json"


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

    @property
    def database_file(self) -> Path:
        """Return an absolute location for the local SQLite database."""
        return self.database_path if self.database_path.is_absolute() else PROJECT_ROOT / self.database_path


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


@lru_cache
def get_settings() -> Settings:
    """Load settings once; environment variables override settings.json."""
    values = _read_json_settings()
    values.update(_environment_overrides())
    return Settings(**values)
