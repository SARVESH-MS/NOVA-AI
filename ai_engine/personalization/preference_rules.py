import re

from ai_engine.personalization.errors import SensitivePreferenceError

SENSITIVE = re.compile(r"(password|api[_ -]?key|access[_ -]?token|auth(?:entication)?[_ -]?token|private[_ -]?key|secret|credential)\s*[:=]", re.I)
CATEGORIES = {"coding_preferences", "response_style", "language_preferences", "learning_preferences"}


class PreferenceRules:
    """Validation rules for preferences expressly supplied by the user."""

    @staticmethod
    def validate(category: str, key: str, value: str) -> None:
        if category not in CATEGORIES:
            raise ValueError("Unsupported preference category.")
        if not key.strip() or not value.strip():
            raise ValueError("Preference key and value are required.")
        if SENSITIVE.search(f"{key}: {value}"):
            raise SensitivePreferenceError("Sensitive information cannot be stored as a preference.")
