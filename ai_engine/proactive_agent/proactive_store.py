from uuid import uuid4

from ai_engine.proactive_agent.models import ProactiveEvent


class ProactiveStore:
    """SQLite persistence for explicitly user-created proactive events."""

    def __init__(self, database) -> None:
        self._database = database

    def create(self, title: str, description: str, trigger_type: str, trigger_time: str | None) -> ProactiveEvent:
        event_id = str(uuid4())
        with self._database.connection() as connection:
            connection.execute(
                "INSERT INTO proactive_events (id,title,description,trigger_type,trigger_time) VALUES (?,?,?,?,?)",
                (event_id, title, description, trigger_type, trigger_time),
            )
        return self.get(event_id)

    def get(self, event_id: str) -> ProactiveEvent:
        with self._database.connection() as connection:
            row = connection.execute("SELECT * FROM proactive_events WHERE id=?", (event_id,)).fetchone()
        if row is None:
            raise KeyError(event_id)
        return self._event(row)

    def list(self) -> list[ProactiveEvent]:
        with self._database.connection() as connection:
            rows = connection.execute("SELECT * FROM proactive_events ORDER BY created_at DESC").fetchall()
        return [self._event(row) for row in rows]

    def update(self, event_id: str, **changes) -> ProactiveEvent:
        event = self.get(event_id)
        values = {field: getattr(event, field) for field in ("title", "description", "trigger_type", "trigger_time", "status")}
        values.update({key: value for key, value in changes.items() if value is not None})
        with self._database.connection() as connection:
            connection.execute(
                "UPDATE proactive_events SET title=?,description=?,trigger_type=?,trigger_time=?,status=? WHERE id=?",
                (values["title"], values["description"], values["trigger_type"], values["trigger_time"], values["status"], event_id),
            )
        return self.get(event_id)

    def complete(self, event_id: str) -> ProactiveEvent:
        return self.update(event_id, status="completed")

    def delete(self, event_id: str) -> bool:
        with self._database.connection() as connection:
            return connection.execute("DELETE FROM proactive_events WHERE id=?", (event_id,)).rowcount > 0

    def mark_triggered(self, event_id: str) -> None:
        with self._database.connection() as connection:
            connection.execute("UPDATE proactive_events SET last_triggered_at=CURRENT_TIMESTAMP WHERE id=?", (event_id,))

    @staticmethod
    def _event(row) -> ProactiveEvent:
        return ProactiveEvent(**{key: row[key] for key in ProactiveEvent.__dataclass_fields__})
