from pathlib import Path
from ai_engine.rag.errors import UnsupportedDocumentError
class DocumentLoader:
 def __init__(self,max_pdf_pages=100):self._max_pdf_pages=max_pdf_pages
 def load(self, filename:str, data:bytes)->str:
  suffix=Path(filename).suffix.lower()
  if suffix in {'.txt','.md'}: return data.decode('utf-8',errors='replace')
  if suffix=='.pdf':
   try:
    from pypdf import PdfReader
    from io import BytesIO
    pages=PdfReader(BytesIO(data)).pages
    if len(pages)>self._max_pdf_pages:raise UnsupportedDocumentError('PDF exceeds the local page limit.')
    return '\n'.join(page.extract_text() or '' for page in pages)
   except Exception as e: raise UnsupportedDocumentError('Unable to extract local PDF text.') from e
  raise UnsupportedDocumentError('Only .txt, .md, and .pdf documents are supported.')
