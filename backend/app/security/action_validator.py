"""Mandatory façade future action modules use before execution."""

from app.security.audit_logger import AuditLogger
from app.security.models import ActionRequest, ValidationResult
from app.security.permission_manager import PermissionManager
from app.security.policy_engine import PolicyEngine


class ActionValidator:
    """Coordinates permission lookup, policy evaluation, and audit logging."""

    def __init__(self, permissions: PermissionManager, policy: PolicyEngine, audit_logger: AuditLogger) -> None:
        self._permissions = permissions
        self._policy = policy
        self._audit_logger = audit_logger

    def validate(self, action: ActionRequest) -> ValidationResult:
        permission = self._permissions.get_decision(action.action_type, action.resource)
        result = self._policy.evaluate(action, permission)
        self._audit_logger.record_validation(action, result)
        return result
