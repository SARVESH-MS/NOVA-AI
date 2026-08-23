from fastapi import APIRouter,HTTPException,Request
from app.schemas.semantic_memory import SemanticMemoryCreate,SemanticMemoryResponse
router=APIRouter(prefix='/semantic-memory',tags=['semantic-memory'])
def view(m):return SemanticMemoryResponse(id=m.id,content=m.content,category=m.category,importance=m.importance)
@router.post('')
def create(p:SemanticMemoryCreate,request:Request):
    try:m=request.app.state.semantic_memory_service.create(p.content,p.category,p.importance)
    except Exception as e:raise HTTPException(422,str(e)) from e
    return {'id':m.id,'status':'created'}
@router.get('')
def list_all(request:Request):return [view(m) for m in request.app.state.semantic_memory_service.list()]
@router.get('/search')
def search(q:str,request:Request):return [view(m) for m in request.app.state.semantic_memory_retriever.retrieve(q)]
@router.delete('/{id}',status_code=204)
def delete(id:str,request:Request):
    if not request.app.state.semantic_memory_service.delete(id):raise HTTPException(404,'Memory not found')
@router.delete('',status_code=204)
def clear(request:Request):request.app.state.semantic_memory_service.clear()
