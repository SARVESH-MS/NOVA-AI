"""FastAPI application entry point for NOVA AI."""

from __future__ import annotations

import logging
import sys
from threading import Thread
from contextlib import asynccontextmanager
from pathlib import Path

# Keep root-level NOVA modules importable when Uvicorn starts from backend/.
PROJECT_ROOT = Path(__file__).resolve().parents[2]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

from app.api.routes.health import router as health_router
from app.api.routes.chat import router as chat_router
from app.core.database import build_database
from app.core.logging import configure_logging
from app.core.settings import get_settings
from app.services.conversation_service import ConversationService
from ai_engine.ollama.client import OllamaClient
from ai_engine.orchestration.chat_orchestrator import ChatOrchestrator
from ai_engine.orchestration.prompt_builder import PromptBuilder
from app.security import ActionValidator, AuditLogger, ConfirmationManager, PermissionManager, PolicyEngine
from ai_engine.speech_to_text.audio_capture import AudioCapture
from ai_engine.speech_to_text.voice_service import VoiceService
from ai_engine.speech_to_text.whisper_engine import WhisperEngine
from app.api.routes.voice import router as voice_router
from app.api.routes.voice_chat import router as voice_chat_router
from app.services.voice_chat_service import VoiceChatService
from app.api.routes.tts import router as tts_router
from ai_engine.text_to_speech.audio_player import AudioPlayer
from ai_engine.text_to_speech.piper_engine import PiperEngine
from ai_engine.text_to_speech.tts_service import TtsService
from ai_engine.memory import MemoryRetriever, MemoryService, MemoryStore
from app.api.routes.memory import router as memory_router
from ai_engine.semantic_memory import EmbeddingEngine, SemanticRetriever, SemanticService, SemanticStore
from app.api.routes.semantic_memory import router as semantic_memory_router
from ai_engine.wake_word import WakeWordEngine, WakeWordService
from app.api.routes.wake_word import router as wake_word_router
from ai_engine.rag import DocumentLoader, RagService, TextChunker, VectorStore
from app.api.routes.rag import router as rag_router
from ai_engine.agent_tools import ToolExecutor,ToolRegistry,ToolService
from ai_engine.agent_tools.permissions import PermissionLayer
from ai_engine.agent_tools.models import Tool
from app.api.routes.agent_tools import router as agent_tools_router
from ai_engine.task_planner import TaskPlannerService,TaskStorage
from app.api.routes.task_planner import router as task_planner_router
from ai_engine.conversation_context import ContextManager,ContextRetriever,ContextStore
from app.api.routes.conversation_context import router as context_router
from ai_engine.proactive_agent import ProactiveRules, ProactiveScheduler, ProactiveService, ProactiveStore
from app.api.routes.proactive_agent import router as proactive_router
from ai_engine.personalization import PersonalizationService, PreferenceRetriever, PreferenceStore
from app.api.routes.personalization import router as personalization_router
from ai_engine.self_learning import FeedbackStore, LearningRetriever, LearningService
from app.api.routes.self_learning import router as learning_router
from ai_engine.reasoning_agent import ReasoningEngine, ReasoningService, ReasoningStore
from app.api.routes.reasoning_agent import router as reasoning_router

logger = logging.getLogger(__name__)
settings = get_settings()


@asynccontextmanager
async def lifespan(application: FastAPI):
    configure_logging(settings)
    database = build_database(settings)
    database.initialize()
    application.state.database = database
    application.state.settings = settings
    permissions = PermissionManager()
    policy = PolicyEngine()
    application.state.permission_manager = permissions
    application.state.policy_engine = policy
    application.state.confirmation_manager = ConfirmationManager()
    application.state.action_validator = ActionValidator(permissions, policy, AuditLogger(database))
    conversation_service = ConversationService(database)
    memory_service = MemoryService(MemoryStore(database), settings.memory_enabled, settings.memory_max_items)
    application.state.memory_service = memory_service
    semantic_service = SemanticService(SemanticStore(database), EmbeddingEngine(settings.project_path(settings.embedding_path), settings.embedding_model), settings.semantic_memory_enabled, settings.memory_max_items)
    application.state.semantic_memory_service = semantic_service
    application.state.semantic_memory_retriever = SemanticRetriever(semantic_service._store, semantic_service._engine, settings.max_semantic_memories)
    rag_service = RagService(DocumentLoader(settings.rag_max_pdf_pages), TextChunker(settings.rag_chunk_size), VectorStore(database), semantic_service._engine, settings.rag_enabled, settings.rag_max_results)
    application.state.rag_service = rag_service
    registry=ToolRegistry(); tool_service=ToolService(ToolExecutor(registry,PermissionLayer()),memory_service,rag_service,settings.agent_tools_enabled)
    registry.register(Tool('calculator','Basic arithmetic',('local_compute',)),tool_service.calculator)
    registry.register(Tool('time','Local system time',('local_read',)),tool_service.local_time)
    registry.register(Tool('memory_search','Search local memories',('local_read',)),tool_service.memory_search)
    registry.register(Tool('knowledge_search','Search local knowledge',('local_read',)),tool_service.knowledge_search)
    application.state.tool_service=tool_service;application.state.agent_tools_enabled=tool_service.enabled
    application.state.task_planner=TaskPlannerService(TaskStorage(database),settings.task_planner_enabled)
    context_store=ContextStore(database);application.state.context_manager=ContextManager(context_store,ContextRetriever(context_store,settings.max_context_messages),settings.conversation_context_enabled)
    proactive_service = ProactiveService(ProactiveStore(database), ProactiveRules(application.state.task_planner, application.state.context_manager), settings.proactive_agent_enabled, settings.max_proactive_suggestions)
    application.state.proactive_service = proactive_service
    application.state.proactive_scheduler = ProactiveScheduler(proactive_service)
    if proactive_service.enabled:
        application.state.proactive_scheduler.start()
    personalization_service = PersonalizationService(PreferenceStore(database), settings.personalization_enabled, settings.max_user_preferences)
    application.state.personalization_service = personalization_service
    application.state.preference_retriever = PreferenceRetriever(personalization_service._store, settings.max_user_preferences)
    learning_service=LearningService(FeedbackStore(database),settings.self_learning_enabled,settings.max_learned_preferences)
    application.state.learning_service=learning_service
    application.state.learning_retriever=LearningRetriever(learning_service._store,settings.max_learned_preferences)
    reasoning_engine=ReasoningEngine(rag_service,application.state.task_planner,application.state.context_manager,personalization_service,learning_service,settings.max_reasoning_context)
    application.state.reasoning_service=ReasoningService(ReasoningStore(database),reasoning_engine,settings.reasoning_agent_enabled,settings.reasoning_history_max_items)
    application.state.chat_orchestrator = ChatOrchestrator(
        conversations=conversation_service,
        prompt_builder=PromptBuilder(
            settings.project_path(Path("packages/prompts/system_prompt.txt")), settings.chat_history_messages
        ),
        memory_retriever=MemoryRetriever(memory_service.store, max_items=5), memory_service=memory_service,
        semantic_retriever=application.state.semantic_memory_retriever, semantic_service=semantic_service,
        rag_service=rag_service, tool_service=tool_service,context_manager=application.state.context_manager, proactive_service=proactive_service, preference_retriever=application.state.preference_retriever, personalization_service=personalization_service, learning_retriever=application.state.learning_retriever, learning_service=learning_service, reasoning_service=application.state.reasoning_service,
        ollama=OllamaClient(
            settings.ollama_base_url, settings.ollama_model,
            settings.ollama_timeout_seconds, settings.ollama_context_tokens,
        ),
    )
    application.state.voice_service = VoiceService(
        capture=AudioCapture(settings.voice_sample_rate, settings.voice_input_device),
        whisper=WhisperEngine(settings.whisper_model, settings.project_path(settings.whisper_models_path)),
        temporary_directory=settings.project_path(settings.voice_temp_audio_path),
        max_duration_seconds=settings.voice_max_duration_seconds,
    )
    application.state.voice_chat_service = VoiceChatService(
        application.state.voice_service, application.state.chat_orchestrator
    )
    application.state.tts_service = TtsService(
        PiperEngine(settings.project_path(settings.tts_model_path), settings.tts_voice, settings.tts_sample_rate),
        AudioPlayer(), settings.project_path(settings.tts_temp_path), settings.tts_enabled,
    )
    def wake_activated():
        application.state.wake_word_service.activated()
        try:
            session = application.state.voice_service.start_recording(5)
        except Exception:
            application.state.wake_word_service.failed()
            logger.exception("Wake-word capture could not start")
            return
        def process_wake_session() -> None:
            try:
                application.state.voice_service.wait_until_ready(session.id, session.duration_seconds + 2)
                transcription, reply = application.state.voice_chat_service.respond(session.id)
                if transcription.text and settings.tts_enabled:
                    application.state.tts_service.speak(reply.response)
                application.state.wake_word_service.completed()
            except Exception:
                application.state.wake_word_service.failed()
                logger.exception("Wake-word local conversation failed")
        Thread(target=process_wake_session, name="nova-wake-conversation", daemon=True).start()
    wake_engine = WakeWordEngine(settings.wake_word, settings.project_path(settings.wake_word_model_path), wake_activated)
    application.state.wake_word_service = WakeWordService(wake_engine, settings.wake_word, False)
    removed = application.state.voice_service.cleanup_expired()
    if removed:
        logger.info("Removed %s stale temporary audio files", removed)
    logger.info("%s backend started on %s:%s", settings.app_name, settings.host, settings.port)
    yield
    application.state.voice_service.shutdown()
    application.state.wake_word_service.stop()
    application.state.proactive_scheduler.stop()
    logger.info("%s backend stopped", settings.app_name)


app = FastAPI(title=settings.app_name, version="0.1.0", lifespan=lifespan)
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins,
    allow_credentials=False,
    allow_methods=["GET", "POST", "PUT", "DELETE"],
    allow_headers=["Content-Type"],
)
app.include_router(health_router, prefix="/api/v1")
app.include_router(chat_router, prefix="/api/v1")
app.include_router(voice_router, prefix="/api/v1")
app.include_router(voice_chat_router, prefix="/api/v1")
app.include_router(tts_router, prefix="/api/v1")
app.include_router(memory_router, prefix="/api/v1")
app.include_router(semantic_memory_router, prefix="/api/v1")
app.include_router(wake_word_router, prefix="/api/v1")
app.include_router(rag_router, prefix="/api/v1")
app.include_router(agent_tools_router, prefix="/api/v1")
app.include_router(task_planner_router, prefix="/api/v1")
app.include_router(context_router, prefix="/api/v1")
app.include_router(proactive_router, prefix="/api/v1")
app.include_router(personalization_router, prefix="/api/v1")
app.include_router(learning_router, prefix="/api/v1")
app.include_router(reasoning_router, prefix="/api/v1")


@app.exception_handler(Exception)
async def unhandled_exception_handler(_: Request, error: Exception) -> JSONResponse:
    logger.exception("Unhandled backend error", exc_info=error)
    return JSONResponse(status_code=500, content={"detail": "An internal NOVA error occurred."})
