"""SQLite persistence for NOVA chat conversations and text messages."""

from __future__ import annotations

from datetime import UTC, datetime
from uuid import uuid4

from ai_engine.ollama.models import ChatMessage
from app.core.database import Database


class ConversationService:
    """Owns conversation/message storage; models never write SQLite directly."""

    def __init__(self, database: Database) -> None:
        self._database = database

    def get_or_create(self, conversation_id: str | None, initial_message: str) -> str:
        if conversation_id:
            with self._database.connection() as connection:
                exists = connection.execute("SELECT 1 FROM conversations WHERE id = ?", (conversation_id,)).fetchone()
            if exists:
                return conversation_id
        identifier = str(uuid4())
        title = initial_message.strip()[:80] or "NOVA conversation"
        with self._database.connection() as connection:
            connection.execute("INSERT INTO conversations (id, title) VALUES (?, ?)", (identifier, title))
        return identifier

    def add_message(self, conversation_id: str, role: str, content: str) -> None:
        timestamp = datetime.now(UTC).isoformat()
        with self._database.connection() as connection:
            connection.execute(
                "INSERT INTO messages (id, conversation_id, role, content, created_at) VALUES (?, ?, ?, ?, ?)",
                (str(uuid4()), conversation_id, role, content, timestamp),
            )
            connection.execute("UPDATE conversations SET updated_at = ? WHERE id = ?", (timestamp, conversation_id))

    def history(self, conversation_id: str) -> list[ChatMessage]:
        with self._database.connection() as connection:
            rows = connection.execute(
                "SELECT role, content FROM messages WHERE conversation_id = ? ORDER BY created_at ASC, rowid ASC",
                (conversation_id,),
            ).fetchall()
        return [ChatMessage(role=row["role"], content=row["content"]) for row in rows]
