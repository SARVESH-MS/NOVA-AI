"""AI orchestration value objects."""

from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class ChatResult:
    conversation_id: str
    response: str
    model: str
