from fastapi import APIRouter,HTTPException,Request
from app.schemas.agent_tools import ToolExecuteRequest,ToolResponse
router=APIRouter(prefix='/tools',tags=['tools'])
@router.post('/list')
def list_tools(request:Request):return [{'name':t.name,'description':t.description,'enabled':t.enabled,'permissions':t.permissions} for t in request.app.state.tool_service.list()]
@router.get('/status')
def status(request:Request):return {'enabled':request.app.state.agent_tools_enabled,'tools':len(request.app.state.tool_service.list())}
@router.post('/execute/{tool_name}',response_model=ToolResponse)
def execute(tool_name:str,payload:ToolExecuteRequest,request:Request):
 try:r=request.app.state.tool_service.execute(tool_name,payload.parameters)
 except Exception as e:raise HTTPException(422,str(e)) from e
 return ToolResponse(tool_name=r.tool_name,success=r.success,data=r.data)
