from ai_engine.agent_tools.errors import ToolPermissionError,ToolValidationError
from ai_engine.agent_tools.models import ToolResult
class ToolExecutor:
 def __init__(self,registry,permissions):self._registry,self._permissions=registry,permissions
 def execute(self,name,params):
  item=self._registry.get(name)
  if not item:raise ToolValidationError('Tool is not registered.')
  tool,handler=item
  if not self._permissions.allow(tool):raise ToolPermissionError('Tool is disabled or unauthorized.')
  try:return ToolResult(name,True,handler(params))
  except ToolValidationError:raise
  except Exception as e:return ToolResult(name,False,{'error':str(e)})
