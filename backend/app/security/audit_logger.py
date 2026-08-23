"""Audit recording for policy decisions and future execution outcomes."""

from __future__ import annotations

import json
import logging
from uuid import uuid4

from app.core.database import Database
from app.security.models import ActionRequest, ValidationResult

logger = logging.getLogger(__name__)


class AuditLogger:
    """Persists non-secret action metadata to the existing SQLite audit table."""

    def __init__(self, database: Database) -> None:
        self._database = database

    def record_validation(self, action: ActionRequest, result: ValidationResult) -> None:
        """Record a policy decision without storing credentials or raw sensitive content."""
        safe_parameters = {key: "[REDACTED]" if "secret" in key.lower() or "password" in key.lower() else value for key, value in action.parameters.items()}
        outcome = "confirmation_required" if result.requires_confirmation else ("permitted" if result.allowed else "blocked")
        try:
            with self._database.connection() as connection:
                connection.execute(
                    """INSERT INTO action_logs (id, task_id, tool_name, risk_level, parameters_json, outcome)
                       VALUES (?, ?, ?, ?, ?, ?)""",
                    (str(uuid4()), action.task_id, action.action_type, result.risk_level.value, json.dumps(safe_parameters), outcome),
                )
        except (TypeError, ValueError, OSError) as error:
            logger.warning("Could not serialize NOVA action audit metadata: %s", error)
        except Exception:
            logger.exception("Could not persist NOVA action audit record")
