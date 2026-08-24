from dataclasses import asdict
from fastapi import APIRouter,HTTPException,Request
from app.schemas.reasoning_agent import ReasoningQuery,ReasoningView
router=APIRouter(prefix='/reasoning',tags=['reasoning-agent'])
def view(x):return ReasoningView(**asdict(x))
@router.post('/query',response_model=ReasoningView)
def query(p:ReasoningQuery,r:Request):
 result=r.app.state.reasoning_service.query(**p.model_dump())
 if result is None:raise HTTPException(409,'Reasoning agent is disabled.')
 return view(result)
@router.get('/history',response_model=list[ReasoningView])
def history(r:Request):return [view(x) for x in r.app.state.reasoning_service.history()]
@router.get('/status')
def status(r:Request):return {'enabled':r.app.state.reasoning_service.enabled,'history_count':len(r.app.state.reasoning_service.history())}
@router.delete('/history/{id}',status_code=204)
def delete(id:str,r:Request):
 if not r.app.state.reasoning_service.delete(id):raise HTTPException(404,'Reasoning result not found')
@router.delete('/history',status_code=204)
def clear(r:Request):r.app.state.reasoning_service.clear()
