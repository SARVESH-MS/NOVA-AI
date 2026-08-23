from app.security.action_validator import ActionValidator
from app.security.models import ActionRequest, PermissionDecision
from app.security.permission_manager import PermissionManager
from app.security.policy_engine import PolicyEngine
from app.security.risk import RiskLevel


class RecordingAuditLogger:
    def __init__(self) -> None:
        self.results = []

    def record_validation(self, _action, result) -> None:
        self.results.append(result)


def build_validator() -> tuple[ActionValidator, PermissionManager, RecordingAuditLogger]:
    permissions = PermissionManager()
    audit = RecordingAuditLogger()
    return ActionValidator(permissions, PolicyEngine(), audit), permissions, audit


def test_unknown_action_fails_closed_as_critical() -> None:
    validator, _, audit = build_validator()
    result = validator.validate(ActionRequest("unknown_action", "desktop"))

    assert result.allowed is False
    assert result.risk_level is RiskLevel.CRITICAL
    assert audit.results == [result]


def test_allowed_low_risk_action_does_not_require_confirmation() -> None:
    validator, permissions, _ = build_validator()
    permissions.set_decision("open_application", "notepad", PermissionDecision.ALLOW)

    result = validator.validate(ActionRequest("open_application", "notepad"))

    assert result.allowed is True
    assert result.requires_confirmation is False
    assert result.risk_level is RiskLevel.LOW


def test_medium_action_requires_confirmation_even_when_allowed() -> None:
    validator, permissions, _ = build_validator()
    permissions.set_decision("rename_file", "C:/example.txt", PermissionDecision.ALLOW)

    result = validator.validate(ActionRequest("rename_file", "C:/example.txt"))

    assert result.allowed is True
    assert result.requires_confirmation is True
    assert result.risk_level is RiskLevel.MEDIUM
