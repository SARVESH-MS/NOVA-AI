"""Ollama integration errors that keep transport concerns out of the API layer."""


class OllamaError(Exception):
    """Base error for local Ollama communication."""


class OllamaUnavailableError(OllamaError):
    """The configured local Ollama server cannot be reached."""


class OllamaModelUnavailableError(OllamaError):
    """The configured local model has not been downloaded."""
