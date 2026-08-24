from __future__ import annotations

from ai_engine.proactive_agent.errors import ProactiveAgentError


class ProactiveService:
    """Coordinates user-controlled reminders and bounded local suggestions."""

    def __init__(self, store, rules, enabled: bool = False, max_suggestions: int = 3) -> None:
        self._store, self._rules = store, rules
        self.enabled, self._max_suggestions = enabled, max_suggestions

    def create(self, title, description, trigger_type, trigger_time):
        if not self.enabled:
            raise ProactiveAgentError("Proactive assistant is disabled.")
        return self._store.create(title, description, trigger_type, trigger_time)

    def list(self):
        return self._store.list()

    def update(self, event_id, **changes):
        return self._store.update(event_id, **changes)

    def complete(self, event_id):
        return self._store.complete(event_id)

    def delete(self, event_id):
        return self._store.delete(event_id)

    def suggestions(self, mark_triggered: bool = False) -> list[str]:
        if not self.enabled:
            return []
        events = self._store.list()
        suggestions = self._rules.suggestions(events)[: self._max_suggestions]
        if mark_triggered:
            for event in events:
                if any(event.title in suggestion for suggestion in suggestions):
                    self._store.mark_triggered(event.id)
        return suggestions
