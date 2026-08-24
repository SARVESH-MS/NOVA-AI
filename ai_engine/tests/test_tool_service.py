from ai_engine.agent_tools import ToolRegistry,ToolExecutor,ToolService
from ai_engine.agent_tools.permissions import PermissionLayer
from ai_engine.agent_tools.models import Tool
def test_calculator_safe_arithmetic():
 s=ToolService(ToolExecutor(ToolRegistry(),PermissionLayer()));s._executor._registry.register(Tool('calculator','',('local_compute',)),s.calculator)
 assert s.execute('calculator',{'expression':'2 + 3 * 4'}).data['result']==14
