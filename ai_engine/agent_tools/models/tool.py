from dataclasses import dataclass
@dataclass(frozen=True,slots=True)
class Tool: name:str; description:str; permissions:tuple[str,...]; enabled:bool=True
@dataclass(frozen=True,slots=True)
class ToolResult: tool_name:str; success:bool; data:dict
