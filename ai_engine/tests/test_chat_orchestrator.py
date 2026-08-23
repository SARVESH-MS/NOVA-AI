from pathlib import Path

from ai_engine.ollama.models import ChatMessage, OllamaChatResponse
from ai_engine.orchestration.chat_orchestrator import ChatOrchestrator
from ai_engine.orchestration.prompt_builder import PromptBuilder


class FakeConversations:
    def __init__(self) -> None:
        self.messages: list[ChatMessage] = []

    def get_or_create(self, _conversation_id: str | None, _message: str) -> str:
        return "conversation-1"

    def add_message(self, _conversation: str, role: str, content: str) -> None:
        self.messages.append(ChatMessage(role, content))

    def history(self, _conversation: str) -> list[ChatMessage]:
        return self.messages


class FakeOllama:
    def __init__(self) -> None:
        self.messages: list[ChatMessage] = []

    def chat(self, messages: list[ChatMessage]) -> OllamaChatResponse:
        self.messages = messages
        return OllamaChatResponse("Local answer", "qwen2.5:3b")


def test_orchestrator_persists_text_and_has_no_execution_path(tmp_path: Path) -> None:
    prompt_file = tmp_path / "system.txt"
    prompt_file.write_text("Text only.", encoding="utf-8")
    conversations, ollama = FakeConversations(), FakeOllama()
    result = ChatOrchestrator(conversations, PromptBuilder(prompt_file, 10), ollama).respond("Hello NOVA")

    assert result.response == "Local answer"
    assert [(item.role, item.content) for item in conversations.messages] == [("user", "Hello NOVA"), ("assistant", "Local answer")]
    assert [(item.role, item.content) for item in ollama.messages] == [("system", "Text only."), ("user", "Hello NOVA")]
