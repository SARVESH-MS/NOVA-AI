from fastapi import APIRouter, HTTPException, Request, status
from ai_engine.memory.errors import SensitiveMemoryError
from app.schemas.memory import MemoryCreateRequest, MemoryEnabledRequest, MemoryResponse, MemoryStatusResponse

router = APIRouter(prefix="/memory", tags=["memory"])
def present(memory): return MemoryResponse(id=memory.id, content=memory.content, category=memory.category, importance=memory.importance)
@router.post("", status_code=status.HTTP_201_CREATED)
def create(payload: MemoryCreateRequest, request: Request):
    try: memory = request.app.state.memory_service.create(payload.content, payload.category, payload.importance)
    except (ValueError, SensitiveMemoryError) as error: raise HTTPException(status_code=422, detail=str(error)) from error
    return {"id": memory.id, "status": "created"}
@router.get("")
def list_memories(request: Request): return [present(item) for item in request.app.state.memory_service.list()]
@router.delete("/{memory_id}", status_code=204)
def delete(memory_id: str, request: Request):
    if not request.app.state.memory_service.delete(memory_id): raise HTTPException(status_code=404, detail="Memory not found.")
@router.delete("", status_code=204)
def clear(request: Request): request.app.state.memory_service.clear()
@router.get("/status", response_model=MemoryStatusResponse)
def memory_status(request: Request):
    service = request.app.state.memory_service
    return MemoryStatusResponse(enabled=service.enabled, total_memories=len(service.list()))
@router.put("/status", response_model=MemoryStatusResponse)
def set_status(payload: MemoryEnabledRequest, request: Request):
    service = request.app.state.memory_service; service.set_enabled(payload.enabled)
    return MemoryStatusResponse(enabled=service.enabled, total_memories=len(service.list()))
