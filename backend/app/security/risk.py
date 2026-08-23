"""Risk taxonomy for every action NOVA may perform."""

from enum import StrEnum


class RiskLevel(StrEnum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    CRITICAL = "critical"


ACTION_RISKS: dict[str, RiskLevel] = {
    "read_information": RiskLevel.LOW,
    "open_application": RiskLevel.LOW,
    "create_folder": RiskLevel.MEDIUM,
    "rename_file": RiskLevel.MEDIUM,
    "move_file": RiskLevel.MEDIUM,
    "delete_file": RiskLevel.HIGH,
    "browser_submission": RiskLevel.HIGH,
    "download": RiskLevel.HIGH,
    "cmd_execution": RiskLevel.CRITICAL,
    "powershell_execution": RiskLevel.CRITICAL,
    "registry_modification": RiskLevel.CRITICAL,
    "windows_settings_change": RiskLevel.CRITICAL,
    "shutdown": RiskLevel.CRITICAL,
    "restart": RiskLevel.CRITICAL,
}


def risk_for_action(action_type: str) -> RiskLevel:
    """Return a fail-closed risk level for a proposed action."""
    return ACTION_RISKS.get(action_type.strip().lower(), RiskLevel.CRITICAL)
