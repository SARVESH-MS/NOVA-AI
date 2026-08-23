class MemoryError(Exception):
    """Base local memory error."""


class SensitiveMemoryError(MemoryError):
    """Memory input appears to contain a secret."""
