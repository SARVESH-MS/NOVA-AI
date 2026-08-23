"""Typed messages exchanged with the Ollama local chat API."""

from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class ChatMessage:
    role: str
    content: str


@dataclass(frozen=True, slots=True)
class OllamaChatResponse:
    content: str
    model: str
