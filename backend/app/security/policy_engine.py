"""Central safety policy. This module authorizes policy, never executes actions."""

from app.security.models import ActionRequest, PermissionDecision, ValidationResult
from app.security.risk import RiskLevel, risk_for_action


class PolicyEngine:
    """Applies conservative default rules to proposed computer actions."""

    def evaluate(self, action: ActionRequest, permission: PermissionDecision) -> ValidationResult:
        risk_level = risk_for_action(action.action_type)
        if not action.action_type.strip() or not action.resource.strip():
            return ValidationResult(False, risk_level, False, "Action type and resource are required.")
        if permission is PermissionDecision.DENY:
            return ValidationResult(False, risk_level, False, "This action is explicitly denied by policy.")
        if risk_level is RiskLevel.CRITICAL:
            return ValidationResult(False, risk_level, False, "Critical actions are disabled by the Phase 1 policy.")
        if risk_level in {RiskLevel.MEDIUM, RiskLevel.HIGH}:
            return ValidationResult(True, risk_level, True, "Explicit user confirmation is required.")
        if permission is PermissionDecision.ASK:
            return ValidationResult(True, risk_level, True, "Permission has not been granted; ask the user first.")
        return ValidationResult(True, risk_level, False, "Action is permitted by policy.")
