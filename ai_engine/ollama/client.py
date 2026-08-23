"""Synchronous, local-only client for Ollama's chat API."""

from __future__ import annotations

import logging

import httpx

from ai_engine.ollama.errors import OllamaModelUnavailableError, OllamaUnavailableError
from ai_engine.ollama.models import ChatMessage, OllamaChatResponse

logger = logging.getLogger(__name__)


class OllamaClient:
    """Calls a local Ollama instance; no cloud endpoint is supported."""

    def __init__(self, base_url: str, model: str, timeout_seconds: float, context_tokens: int) -> None:
        self._base_url = base_url.rstrip("/")
        self._model = model
        self._timeout_seconds = timeout_seconds
        self._context_tokens = context_tokens

    @property
    def model(self) -> str:
        return self._model

    def chat(self, messages: list[ChatMessage]) -> OllamaChatResponse:
        """Generate text from locally supplied messages and return no executable output."""
        self._assert_model_available()
        payload = {
            "model": self._model,
            "messages": [{"role": message.role, "content": message.content} for message in messages],
            "stream": False,
            "options": {"num_ctx": self._context_tokens},
        }
        try:
            with httpx.Client(timeout=self._timeout_seconds) as client:
                response = client.post(f"{self._base_url}/api/chat", json=payload)
                response.raise_for_status()
                data = response.json()
        except httpx.HTTPError as error:
            logger.warning("Local Ollama chat request failed: %s", error)
            raise OllamaUnavailableError("Local Ollama is unavailable. Start Ollama and try again.") from error
        content = data.get("message", {}).get("content")
        if not isinstance(content, str):
            raise OllamaUnavailableError("Local Ollama returned an invalid chat response.")
        return OllamaChatResponse(content=content.strip(), model=self._model)

    def _assert_model_available(self) -> None:
        try:
            with httpx.Client(timeout=self._timeout_seconds) as client:
                response = client.get(f"{self._base_url}/api/tags")
                response.raise_for_status()
                models = response.json().get("models", [])
        except httpx.HTTPError as error:
            logger.warning("Local Ollama availability check failed: %s", error)
            raise OllamaUnavailableError("Local Ollama is unavailable. Start Ollama and try again.") from error
        names = {item.get("name") for item in models if isinstance(item, dict)}
        if self._model not in names:
            raise OllamaModelUnavailableError(f"Local Ollama model '{self._model}' is not installed.")
