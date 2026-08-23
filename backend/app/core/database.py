"""SQLite connection lifecycle and SQL migration runner."""

from __future__ import annotations

import logging
import sqlite3
from contextlib import contextmanager
from pathlib import Path
from typing import Iterator

from app.core.settings import PROJECT_ROOT, Settings

logger = logging.getLogger(__name__)
MIGRATIONS_DIRECTORY = PROJECT_ROOT / "database" / "migrations"


class Database:
    """Owns SQLite connections and applies ordered, transactional migrations."""

    def __init__(self, database_file: Path) -> None:
        self._database_file = database_file

    @contextmanager
    def connection(self) -> Iterator[sqlite3.Connection]:
        connection = sqlite3.connect(self._database_file)
        connection.row_factory = sqlite3.Row
        try:
            yield connection
            connection.commit()
        except sqlite3.Error:
            connection.rollback()
            raise
        finally:
            connection.close()

    def initialize(self) -> None:
        self._database_file.parent.mkdir(parents=True, exist_ok=True)
        with self.connection() as connection:
            connection.execute("PRAGMA foreign_keys = ON")
            connection.execute(
                "CREATE TABLE IF NOT EXISTS schema_migrations (version TEXT PRIMARY KEY, applied_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP)"
            )
            applied = {row["version"] for row in connection.execute("SELECT version FROM schema_migrations")}
            for migration_file in sorted(MIGRATIONS_DIRECTORY.glob("*.sql")):
                if migration_file.name in applied:
                    continue
                logger.info("Applying database migration %s", migration_file.name)
                connection.executescript(migration_file.read_text(encoding="utf-8"))
                connection.execute("INSERT INTO schema_migrations (version) VALUES (?)", (migration_file.name,))

    def is_healthy(self) -> bool:
        try:
            with self.connection() as connection:
                return connection.execute("SELECT 1").fetchone()[0] == 1
        except sqlite3.Error:
            logger.exception("SQLite health check failed")
            return False


def build_database(settings: Settings) -> Database:
    return Database(settings.database_file)
