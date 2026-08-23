"""One-time confirmation records for approved future actions."""

from __future__ import annotations

from dataclasses import dataclass
from uuid import uuid4


@dataclass(frozen=True, slots=True)
class Confirmation:
    id: str
    action_summary: str
    approved: bool | None = None


class ConfirmationManager:
    """Keeps pending confirmations in memory until persistent UI flow is added."""

    def __init__(self) -> None:
        self._confirmations: dict[str, Confirmation] = {}

    def request(self, action_summary: str) -> Confirmation:
        confirmation = Confirmation(id=str(uuid4()), action_summary=action_summary)
        self._confirmations[confirmation.id] = confirmation
        return confirmation

    def resolve(self, confirmation_id: str, approved: bool) -> Confirmation | None:
        current = self._confirmations.pop(confirmation_id, None)
        if current is None:
            return None
        return Confirmation(id=current.id, action_summary=current.action_summary, approved=approved)
