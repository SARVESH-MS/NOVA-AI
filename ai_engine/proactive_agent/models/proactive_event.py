from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class ProactiveEvent:
    id: str
    title: str
    description: str
    trigger_type: str
    trigger_time: str | None
    status: str
    created_at: str | None = None
    last_triggered_at: str | None = None
