import ast,operator
from datetime import datetime
from ai_engine.agent_tools.errors import ToolValidationError
from ai_engine.agent_tools.models import ToolResult
class ToolService:
 def __init__(self,executor,memory_service=None,rag_service=None,enabled=True):self._executor,self._memory,self._rag,self.enabled=executor,memory_service,rag_service,enabled
 def list(self):return self._executor._registry.list()
 def execute(self,name,params):
  if not self.enabled:return ToolResult(name,False,{'error':'Agent tools are disabled in local NOVA settings.'})
  return self._executor.execute(name,params)
 def calculator(self,p):
  expr=p.get('expression','')
  if len(expr)>100:raise ToolValidationError('Expression too long.')
  allowed={ast.Add:operator.add,ast.Sub:operator.sub,ast.Mult:operator.mul,ast.Div:operator.truediv,ast.USub:operator.neg}
  def ev(n):
   if isinstance(n,ast.Constant) and isinstance(n.value,(int,float)):return n.value
   if isinstance(n,ast.UnaryOp) and type(n.op) in allowed:return allowed[type(n.op)](ev(n.operand))
   if isinstance(n,ast.BinOp) and type(n.op) in allowed:return allowed[type(n.op)](ev(n.left),ev(n.right))
   raise ToolValidationError('Only basic arithmetic is allowed.')
  return {'result':ev(ast.parse(expr,mode='eval').body)}
 def local_time(self,p):return {'time':datetime.now().astimezone().isoformat()}
 def memory_search(self,p):return {'memories':[m.content for m in self._memory.store.search(p.get('query',''),5)]} if self._memory else {'memories':[]}
 def knowledge_search(self,p):return {'knowledge':[c.content for c in self._rag.search(p.get('query',''))]} if self._rag else {'knowledge':[]}
