from pathlib import Path

from ai_engine.ollama.models import ChatMessage
from ai_engine.orchestration.prompt_builder import PromptBuilder


def test_prompt_builder_bounds_dynamic_and_history_context(tmp_path: Path):
    prompt = tmp_path / "system.txt"
    prompt.write_text("local system", encoding="utf-8")
    builder = PromptBuilder(prompt, max_history_messages=50)
    history = [ChatMessage(role="user", content="x" * 4_000) for _ in range(20)]
    result = builder.build(history, reasoning_context="y" * 20_000)
    assert len(result[0].content) <= builder._MAX_DYNAMIC_CONTEXT_CHARS
    assert sum(len(message.content) for message in result[1:]) <= builder._MAX_HISTORY_CHARS
