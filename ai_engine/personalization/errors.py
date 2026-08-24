class PersonalizationError(Exception):
    """Base local personalization error."""


class SensitivePreferenceError(PersonalizationError):
    """Raised when an explicit preference appears to contain a secret."""
