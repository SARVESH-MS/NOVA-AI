"""Builds bounded, text-only model context from persisted messages."""

from pathlib import Path

from ai_engine.ollama.models import ChatMessage


class PromptBuilder:
    def __init__(self, system_prompt_path: Path, max_history_messages: int) -> None:
        self._system_prompt = system_prompt_path.read_text(encoding="utf-8").strip()
        self._max_history_messages = max_history_messages

    def build(self, history: list[ChatMessage], memories=(), knowledge=(), tool_results=(), context=(), proactive_suggestions=(), preferences=(), learned_preferences=(), reasoning_context='') -> list[ChatMessage]:
        memory_context = "\n".join(f"- {memory.content}" for memory in memories)
        knowledge_context = "\n\n".join(f"Source: {chunk.filename}\n{chunk.content}" for chunk in knowledge)
        system = self._system_prompt
        if memory_context: system += f"\n\nRelevant user memory:\n{memory_context}"
        if knowledge_context: system += f"\n\nRelevant local knowledge:\n{knowledge_context}"
        if tool_results: system += "\n\nLocal tool results:\n" + "\n".join(f"- {r.tool_name}: {r.data}" for r in tool_results if r.success)
        if context: system += "\n\nRelevant conversation context:\n<previous conversation>\n"+"\n".join(f"{m.role}: {m.content}" for m in context)+"\n</previous conversation>"
        if proactive_suggestions: system += "\n\n<proactive suggestions>\n" + "\n".join(f"- {suggestion}" for suggestion in proactive_suggestions) + "\n</proactive suggestions>"
        if preferences: system += "\n\n<user preferences>\n" + "\n".join(f"- {preference.key}: {preference.value}" for preference in preferences) + "\n</user preferences>"
        if learned_preferences: system += "\n\n<learned preferences>\n" + "\n".join(f"- {item.preferred_behavior}" for item in learned_preferences) + "\n</learned preferences>"
        if reasoning_context: system += "\n\n<reasoning_context>\n" + reasoning_context + "\n</reasoning_context>"
        return [ChatMessage(role="system", content=system), *history[-self._max_history_messages :]]
