"""Value objects shared by the NOVA security services."""

from __future__ import annotations

from dataclasses import dataclass, field
from enum import StrEnum
from typing import Any

from app.security.risk import RiskLevel


class PermissionDecision(StrEnum):
    ALLOW = "allow"
    DENY = "deny"
    ASK = "ask"


@dataclass(frozen=True, slots=True)
class ActionRequest:
    """A normalized request that must be validated before any execution."""

    action_type: str
    resource: str
    parameters: dict[str, Any] = field(default_factory=dict)
    task_id: str | None = None


@dataclass(frozen=True, slots=True)
class ValidationResult:
    allowed: bool
    risk_level: RiskLevel
    requires_confirmation: bool
    reason: str
