"""Builds bounded, text-only model context from persisted messages."""

from pathlib import Path

from ai_engine.ollama.models import ChatMessage


class PromptBuilder:
    def __init__(self, system_prompt_path: Path, max_history_messages: int) -> None:
        self._system_prompt = system_prompt_path.read_text(encoding="utf-8").strip()
        self._max_history_messages = max_history_messages

    def build(self, history: list[ChatMessage]) -> list[ChatMessage]:
        return [ChatMessage(role="system", content=self._system_prompt), *history[-self._max_history_messages :]]
