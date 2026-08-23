from __future__ import annotations

from datetime import UTC, datetime
from uuid import uuid4

from ai_engine.memory.models import Memory


class MemoryStore:
    def __init__(self, database) -> None:
        self._database = database

    def create(self, content: str, category: str, importance: str) -> Memory:
        identifier, now = str(uuid4()), datetime.now(UTC)
        with self._database.connection() as connection:
            connection.execute("INSERT INTO memories (id, content, category, importance, created_at, updated_at) VALUES (?, ?, ?, ?, ?, ?)", (identifier, content, category, importance, now.isoformat(), now.isoformat()))
        return self.get(identifier)

    def get(self, identifier: str) -> Memory:
        with self._database.connection() as connection:
            row = connection.execute("SELECT * FROM memories WHERE id = ?", (identifier,)).fetchone()
        if row is None: raise KeyError(identifier)
        return self._memory(row)

    def list(self) -> list[Memory]:
        with self._database.connection() as connection:
            rows = connection.execute("SELECT * FROM memories ORDER BY updated_at DESC").fetchall()
        return [self._memory(row) for row in rows]

    def delete(self, identifier: str) -> bool:
        with self._database.connection() as connection:
            return connection.execute("DELETE FROM memories WHERE id = ?", (identifier,)).rowcount > 0

    def clear(self) -> None:
        with self._database.connection() as connection: connection.execute("DELETE FROM memories")

    def search(self, query: str, limit: int) -> list[Memory]:
        words = [word.lower() for word in query.split() if len(word) > 2]
        memories = self.list()
        ranked = sorted(memories, key=lambda item: sum(word in item.content.lower() for word in words), reverse=True)
        selected = [item for item in ranked if not words or any(word in item.content.lower() for word in words)][:limit]
        now = datetime.now(UTC).isoformat()
        with self._database.connection() as connection:
            for item in selected: connection.execute("UPDATE memories SET last_accessed_at = ? WHERE id = ?", (now, item.id))
        return selected

    @staticmethod
    def _memory(row) -> Memory:
        parse = lambda value: datetime.fromisoformat(value) if value else None
        return Memory(row["id"], row["content"], row["category"], row["importance"], parse(row["created_at"]), parse(row["updated_at"]), parse(row["last_accessed_at"]))
