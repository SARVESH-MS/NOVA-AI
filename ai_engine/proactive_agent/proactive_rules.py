from datetime import datetime, timezone


class ProactiveRules:
    """Deterministic, local-only rule evaluation for user-configured events."""

    def __init__(self, task_planner=None, context_manager=None) -> None:
        self._task_planner = task_planner
        self._context_manager = context_manager

    def suggestions(self, events, now: datetime | None = None) -> list[str]:
        now = now or datetime.now(timezone.utc)
        suggestions: list[str] = []
        for event in events:
            if event.status != "pending" or not self._is_due(event.trigger_time, now):
                continue
            if event.trigger_type == "incomplete_task_reminder" and not self._has_incomplete_tasks():
                continue
            if event.trigger_type == "conversation_follow_up_reminder" and not self._has_conversation_data():
                continue
            detail = f": {event.description}" if event.description else ""
            suggestions.append(f"Reminder — {event.title}{detail}")
        return suggestions

    @staticmethod
    def _is_due(trigger_time: str | None, now: datetime) -> bool:
        if not trigger_time:
            return False
        try:
            value = datetime.fromisoformat(trigger_time.replace("Z", "+00:00"))
        except ValueError:
            return False
        if value.tzinfo is None:
            value = value.replace(tzinfo=timezone.utc)
        return value <= now

    def _has_incomplete_tasks(self) -> bool:
        return bool(self._task_planner and any(task.status != "completed" for task in self._task_planner.list()))

    def _has_conversation_data(self) -> bool:
        return bool(self._context_manager and self._context_manager.list())
