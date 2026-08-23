"""Coordinates persisted conversation context and local text generation."""

from ai_engine.ollama.client import OllamaClient
from ai_engine.orchestration.models import ChatResult
from ai_engine.orchestration.prompt_builder import PromptBuilder


class ChatOrchestrator:
    """Generates textual replies only; it has no execution/tool dependency."""

    def __init__(self, conversations, prompt_builder: PromptBuilder, ollama: OllamaClient) -> None:
        self._conversations = conversations
        self._prompt_builder = prompt_builder
        self._ollama = ollama

    def respond(self, message: str, conversation_id: str | None = None) -> ChatResult:
        conversation = self._conversations.get_or_create(conversation_id, message)
        self._conversations.add_message(conversation, "user", message)
        response = self._ollama.chat(self._prompt_builder.build(self._conversations.history(conversation)))
        self._conversations.add_message(conversation, "assistant", response.content)
        return ChatResult(conversation_id=conversation, response=response.content, model=response.model)
