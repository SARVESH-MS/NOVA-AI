"""Coordinates persisted conversation context and local text generation."""

from ai_engine.ollama.client import OllamaClient
from ai_engine.orchestration.models import ChatResult
from ai_engine.orchestration.prompt_builder import PromptBuilder


class ChatOrchestrator:
    """Generates textual replies only; it has no execution/tool dependency."""

    def __init__(self, conversations, prompt_builder: PromptBuilder, ollama: OllamaClient, memory_retriever=None, memory_service=None, semantic_retriever=None, semantic_service=None, rag_service=None, tool_service=None, context_manager=None, proactive_service=None, preference_retriever=None, personalization_service=None, learning_retriever=None, learning_service=None, reasoning_service=None) -> None:
        self._conversations = conversations
        self._prompt_builder = prompt_builder
        self._ollama = ollama
        self._memory_retriever = memory_retriever
        self._memory_service = memory_service
        self._semantic_retriever, self._semantic_service = semantic_retriever, semantic_service
        self._rag_service = rag_service
        self._tool_service = tool_service
        self._context_manager=context_manager
        self._proactive_service=proactive_service
        self._preference_retriever,self._personalization_service=preference_retriever,personalization_service
        self._learning_retriever,self._learning_service=learning_retriever,learning_service
        self._reasoning_service=reasoning_service

    def respond(self, message: str, conversation_id: str | None = None) -> ChatResult:
        conversation = self._conversations.get_or_create(conversation_id, message)
        self._conversations.add_message(conversation, "user", message)
        memories = self._semantic_retriever.retrieve(message) if self._semantic_retriever and self._semantic_service.enabled else (self._memory_retriever.retrieve(message, self._memory_service.enabled) if self._memory_retriever else [])
        knowledge = self._rag_service.search(message) if self._rag_service else []
        tools=[]
        if self._tool_service and message.lower().startswith('calculate '): tools=[self._tool_service.execute('calculator',{'expression':message[10:]})]
        elif self._tool_service and 'time' in message.lower(): tools=[self._tool_service.execute('time',{})]
        context=self._context_manager.retrieve(conversation,message) if self._context_manager else []
        suggestions=self._proactive_service.suggestions() if self._proactive_service else []
        preferences=self._preference_retriever.retrieve(message, self._personalization_service.enabled) if self._preference_retriever and self._personalization_service else []
        learned=self._learning_retriever.retrieve(message,self._learning_service.enabled) if self._learning_retriever and self._learning_service else []
        reasoning=self._reasoning_service.query(message) if self._reasoning_service else None
        response = self._ollama.chat(self._prompt_builder.build(self._conversations.history(conversation), memories, knowledge, tools, context, suggestions, preferences, learned, reasoning.reasoning_summary if reasoning else ''))
        self._conversations.add_message(conversation, "assistant", response.content)
        return ChatResult(conversation_id=conversation, response=response.content, model=response.model)
