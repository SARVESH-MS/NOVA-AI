class ToolRegistry:
 def __init__(self):self._tools={}
 def register(self,tool,handler):self._tools[tool.name]=(tool,handler)
 def list(self):return [item[0] for item in self._tools.values()]
 def get(self,name):return self._tools.get(name)
