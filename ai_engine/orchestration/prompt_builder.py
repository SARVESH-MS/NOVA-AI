"""Builds bounded, text-only model context from persisted messages."""

from pathlib import Path

from ai_engine.ollama.models import ChatMessage


class PromptBuilder:
    def __init__(self, system_prompt_path: Path, max_history_messages: int) -> None:
        self._system_prompt = system_prompt_path.read_text(encoding="utf-8").strip()
        self._max_history_messages = max_history_messages

    def build(self, history: list[ChatMessage], memories=(), knowledge=()) -> list[ChatMessage]:
        memory_context = "\n".join(f"- {memory.content}" for memory in memories)
        knowledge_context = "\n\n".join(f"Source: {chunk.filename}\n{chunk.content}" for chunk in knowledge)
        system = self._system_prompt
        if memory_context: system += f"\n\nRelevant user memory:\n{memory_context}"
        if knowledge_context: system += f"\n\nRelevant local knowledge:\n{knowledge_context}"
        return [ChatMessage(role="system", content=system), *history[-self._max_history_messages :]]
