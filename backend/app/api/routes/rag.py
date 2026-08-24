import asyncio
from fastapi import APIRouter,File,HTTPException,Request,UploadFile
from app.schemas.rag import RagSearchRequest,RagDocumentResponse,RagChunkResponse
router=APIRouter(prefix='/rag',tags=['rag'])
def doc(d):return RagDocumentResponse(id=d.id,filename=d.filename,content_type=d.content_type,chunk_count=d.chunk_count)
@router.post('/documents/upload')
async def upload(file:UploadFile=File(...),request:Request=None):
 try:
  data=await file.read()
  if len(data)>request.app.state.settings.rag_max_upload_bytes:raise HTTPException(413,'Document exceeds the local upload size limit.')
  d=await asyncio.wait_for(asyncio.to_thread(request.app.state.rag_service.add_document,file.filename or 'document.txt',data,file.content_type or 'application/octet-stream'),timeout=request.app.state.settings.rag_extraction_timeout_seconds)
 except HTTPException:raise
 except TimeoutError as e:raise HTTPException(422,'Document processing exceeded the local time limit.') from e
 except Exception as e:raise HTTPException(422,'Document could not be processed locally.') from e
 return doc(d)
@router.get('/documents')
def documents(request:Request):return [doc(d) for d in request.app.state.rag_service.documents()]
@router.delete('/documents/{id}',status_code=204)
def delete(id:str,request:Request):
 if not request.app.state.rag_service.delete(id):raise HTTPException(404,'Document not found')
@router.post('/search')
def search(payload:RagSearchRequest,request:Request):return [RagChunkResponse(document_id=c.document_id,filename=c.filename,content=c.content) for c in request.app.state.rag_service.search(payload.query)]
@router.get('/status')
def status(request:Request):
 s=request.app.state.rag_service;return {'enabled':s.enabled,'document_count':len(s.documents())}
