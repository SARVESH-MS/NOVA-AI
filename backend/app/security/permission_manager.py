"""Permission decisions; persistence will be added through repositories later."""

from __future__ import annotations

from app.security.models import PermissionDecision


class PermissionManager:
    """Resolves the narrowest matching permission with a safe ASK default."""

    def __init__(self) -> None:
        self._decisions: dict[tuple[str, str], PermissionDecision] = {}

    def set_decision(self, action_type: str, resource: str, decision: PermissionDecision) -> None:
        self._decisions[(action_type.lower(), resource)] = decision

    def get_decision(self, action_type: str, resource: str) -> PermissionDecision:
        action_type = action_type.lower()
        return self._decisions.get(
            (action_type, resource), self._decisions.get((action_type, "*"), PermissionDecision.ASK)
        )
