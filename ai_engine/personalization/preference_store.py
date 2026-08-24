from __future__ import annotations

from uuid import uuid4

from ai_engine.personalization.models import Preference


class PreferenceStore:
    def __init__(self, database) -> None:
        self._database = database

    def create(self, category: str, key: str, value: str, source: str = "user_explicit", enabled: bool = True) -> Preference:
        identifier = str(uuid4())
        with self._database.connection() as connection:
            connection.execute("INSERT INTO personalization_preferences (id,category,preference_key,value,source,enabled) VALUES (?,?,?,?,?,?)", (identifier, category, key, value, source, int(enabled)))
        return self.get(identifier)

    def get(self, identifier: str) -> Preference:
        with self._database.connection() as connection:
            row = connection.execute("SELECT * FROM personalization_preferences WHERE id=?", (identifier,)).fetchone()
        if row is None:
            raise KeyError(identifier)
        return self._preference(row)

    def list(self) -> list[Preference]:
        with self._database.connection() as connection:
            rows = connection.execute("SELECT * FROM personalization_preferences ORDER BY updated_at DESC").fetchall()
        return [self._preference(row) for row in rows]

    def update(self, identifier: str, **changes) -> Preference:
        preference = self.get(identifier)
        values = {"category": preference.category, "key": preference.key, "value": preference.value, "enabled": preference.enabled}
        values.update({name: value for name, value in changes.items() if value is not None})
        with self._database.connection() as connection:
            connection.execute("UPDATE personalization_preferences SET category=?,preference_key=?,value=?,enabled=?,updated_at=CURRENT_TIMESTAMP WHERE id=?", (values["category"], values["key"], values["value"], int(values["enabled"]), identifier))
        return self.get(identifier)

    def delete(self, identifier: str) -> bool:
        with self._database.connection() as connection:
            return connection.execute("DELETE FROM personalization_preferences WHERE id=?", (identifier,)).rowcount > 0

    def clear(self) -> None:
        with self._database.connection() as connection:
            connection.execute("DELETE FROM personalization_preferences")

    @staticmethod
    def _preference(row) -> Preference:
        return Preference(row["id"], row["category"], row["preference_key"], row["value"], row["source"], bool(row["enabled"]), row["created_at"], row["updated_at"])
