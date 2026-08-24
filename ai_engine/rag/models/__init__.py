from dataclasses import dataclass
@dataclass(frozen=True, slots=True)
class Document: id:str; filename:str; content_type:str; chunk_count:int
@dataclass(frozen=True, slots=True)
class KnowledgeChunk: id:str; document_id:str; filename:str; content:str; embedding:list[float]
