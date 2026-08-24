"""Builds bounded, text-only model context from persisted messages."""

from pathlib import Path

from ai_engine.ollama.models import ChatMessage


class PromptBuilder:
    _MAX_DYNAMIC_CONTEXT_CHARS = 12_000
    _MAX_HISTORY_CHARS = 12_000
    _MAX_MESSAGE_CHARS = 2_000

    def __init__(self, system_prompt_path: Path, max_history_messages: int) -> None:
        self._system_prompt = system_prompt_path.read_text(encoding="utf-8").strip()
        self._max_history_messages = max_history_messages

    def build(self, history: list[ChatMessage], memories=(), knowledge=(), tool_results=(), context=(), proactive_suggestions=(), preferences=(), learned_preferences=(), reasoning_context='') -> list[ChatMessage]:
        memory_context = "\n".join(f"- {memory.content}" for memory in memories)
        knowledge_context = "\n\n".join(f"Source: {chunk.filename}\n{chunk.content}" for chunk in knowledge)
        system = self._system_prompt
        sections = [
            ("Relevant user memory:\n", memory_context),
            ("Relevant local knowledge:\n", knowledge_context),
            ("Local tool results:\n", "\n".join(f"- {r.tool_name}: {r.data}" for r in tool_results if r.success)),
            ("Relevant conversation context:\n<previous conversation>\n", "\n".join(f"{m.role}: {m.content}" for m in context) + ("\n</previous conversation>" if context else "")),
            ("<proactive suggestions>\n", "\n".join(f"- {suggestion}" for suggestion in proactive_suggestions) + ("\n</proactive suggestions>" if proactive_suggestions else "")),
            ("<user preferences>\n", "\n".join(f"- {preference.key}: {preference.value}" for preference in preferences) + ("\n</user preferences>" if preferences else "")),
            ("<learned preferences>\n", "\n".join(f"- {item.preferred_behavior}" for item in learned_preferences) + ("\n</learned preferences>" if learned_preferences else "")),
            ("<reasoning_context>\n", reasoning_context + ("\n</reasoning_context>" if reasoning_context else "")),
        ]
        for title, content in sections:
            if not content or len(system) >= self._MAX_DYNAMIC_CONTEXT_CHARS:
                continue
            available = self._MAX_DYNAMIC_CONTEXT_CHARS - len(system) - len(title) - 2
            system += f"\n\n{title}{content[:max(0, available)]}"
        selected: list[ChatMessage] = []
        remaining = self._MAX_HISTORY_CHARS
        for message in reversed(history[-self._max_history_messages:]):
            content = message.content[: self._MAX_MESSAGE_CHARS]
            if remaining <= 0:
                break
            selected.append(ChatMessage(role=message.role, content=content[:remaining]))
            remaining -= len(content)
        return [ChatMessage(role="system", content=system), *reversed(selected)]
