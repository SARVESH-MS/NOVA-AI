from fastapi import APIRouter,HTTPException,Request
from app.schemas.conversation_context import ConversationCreate,ContextMessageCreate
router=APIRouter(prefix='/conversations',tags=['conversations'])
@router.post('')
def create(p:ConversationCreate,request:Request):return {'id':request.app.state.context_manager.create(p.title)}
@router.get('')
def list_all(request:Request):return [dict(r) for r in request.app.state.context_manager.list()]
@router.get('/{id}')
def get(id:str,request:Request):return [{'role':m.role,'content':m.content,'created_at':m.created_at} for m in request.app.state.context_manager.messages(id)]
@router.post('/{id}/messages')
def add(id:str,p:ContextMessageCreate,request:Request):request.app.state.context_manager.add(id,p.role,p.content);return {'status':'saved'}
@router.delete('/{id}',status_code=204)
def delete(id:str,request:Request):
 if not request.app.state.context_manager.delete(id):raise HTTPException(404,'Conversation not found')
@router.delete('',status_code=204)
def clear_all(request:Request):request.app.state.context_manager.clear_all()
