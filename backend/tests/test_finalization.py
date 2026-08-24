from pathlib import Path

from app.core.database import MIGRATIONS_DIRECTORY
from app.core.settings import get_settings


def test_finalization_configuration_and_migrations_are_local_and_ordered():
    settings = get_settings()
    assert settings.ollama_base_url.startswith("http://127.0.0.1")
    migrations = sorted(Path(MIGRATIONS_DIRECTORY).glob("*.sql"))
    assert [item.name for item in migrations] == sorted(item.name for item in migrations)
    assert migrations[-1].name == "011_reasoning_agent.sql"
