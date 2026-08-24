from fastapi import APIRouter,File,HTTPException,Request,UploadFile
from app.schemas.rag import RagSearchRequest,RagDocumentResponse,RagChunkResponse
router=APIRouter(prefix='/rag',tags=['rag'])
def doc(d):return RagDocumentResponse(id=d.id,filename=d.filename,content_type=d.content_type,chunk_count=d.chunk_count)
@router.post('/documents/upload')
async def upload(file:UploadFile=File(...),request:Request=None):
 try:d=request.app.state.rag_service.add_document(file.filename or 'document.txt',await file.read(),file.content_type or 'application/octet-stream')
 except Exception as e:raise HTTPException(422,str(e)) from e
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
