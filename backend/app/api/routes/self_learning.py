from dataclasses import asdict
from fastapi import APIRouter,HTTPException,Request
from ai_engine.self_learning.errors import SensitiveFeedbackError
from app.schemas.self_learning import FeedbackCreate,FeedbackUpdate,FeedbackView
router=APIRouter(prefix='/learning/feedback',tags=['self-learning'])
def view(x):return FeedbackView(**asdict(x))
@router.post('',response_model=FeedbackView)
def create(p:FeedbackCreate,r:Request):
 try:return view(r.app.state.learning_service.create(**p.model_dump()))
 except (ValueError,SensitiveFeedbackError) as e:raise HTTPException(422,str(e)) from e
@router.get('',response_model=list[FeedbackView])
def list_all(r:Request):return [view(x) for x in r.app.state.learning_service.list()]
@router.get('/{id}',response_model=FeedbackView)
def get(id:str,r:Request):
 try:return view(r.app.state.learning_service.get(id))
 except KeyError as e:raise HTTPException(404,'Feedback not found') from e
@router.put('/{id}',response_model=FeedbackView)
def update(id:str,p:FeedbackUpdate,r:Request):
 try:return view(r.app.state.learning_service.update(id,**p.model_dump()))
 except KeyError as e:raise HTTPException(404,'Feedback not found') from e
 except (ValueError,SensitiveFeedbackError) as e:raise HTTPException(422,str(e)) from e
@router.delete('/{id}',status_code=204)
def delete(id:str,r:Request):
 if not r.app.state.learning_service.delete(id):raise HTTPException(404,'Feedback not found')
@router.delete('',status_code=204)
def clear(r:Request):r.app.state.learning_service.clear()
