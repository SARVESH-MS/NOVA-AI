from fastapi import APIRouter,HTTPException,Request
from app.schemas.task_planner import TaskCreate,TaskUpdate,TaskView,PlanRequest
router=APIRouter(prefix='/tasks',tags=['tasks'])
def view(t):return TaskView(id=t.id,title=t.title,description=t.description,priority=t.priority,status=t.status,deadline=t.deadline)
@router.post('',response_model=TaskView)
def create(p:TaskCreate,request:Request):return view(request.app.state.task_planner.create(p.title,p.description,p.priority,p.deadline))
@router.get('')
def list_tasks(request:Request):return [view(t) for t in request.app.state.task_planner.list()]
@router.post('/plan')
def plan(p:PlanRequest,request:Request):return {'plan':request.app.state.task_planner.plan(p.goal)}
@router.get('/{id}',response_model=TaskView)
def get(id:str,request:Request):
 try:return view(request.app.state.task_planner.get(id))
 except KeyError:raise HTTPException(404,'Task not found')
@router.put('/{id}',response_model=TaskView)
def update(id:str,p:TaskUpdate,request:Request):
 try:return view(request.app.state.task_planner.update(id,**p.model_dump()))
 except KeyError:raise HTTPException(404,'Task not found')
@router.delete('/{id}',status_code=204)
def delete(id:str,request:Request):
 if not request.app.state.task_planner.delete(id):raise HTTPException(404,'Task not found')
@router.post('/{id}/complete',response_model=TaskView)
def complete(id:str,request:Request):return view(request.app.state.task_planner.complete(id))
