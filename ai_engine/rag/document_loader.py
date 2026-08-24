from pathlib import Path
from ai_engine.rag.errors import UnsupportedDocumentError
class DocumentLoader:
 def load(self, filename:str, data:bytes)->str:
  suffix=Path(filename).suffix.lower()
  if suffix in {'.txt','.md'}: return data.decode('utf-8',errors='replace')
  if suffix=='.pdf':
   try:
    from pypdf import PdfReader
    from io import BytesIO
    return '\n'.join(page.extract_text() or '' for page in PdfReader(BytesIO(data)).pages)
   except Exception as e: raise UnsupportedDocumentError('Unable to extract local PDF text.') from e
  raise UnsupportedDocumentError('Only .txt, .md, and .pdf documents are supported.')
