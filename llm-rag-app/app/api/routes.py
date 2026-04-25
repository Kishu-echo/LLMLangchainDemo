from fastapi import APIRouter, UploadFile , File
import shutil
from app.services.ingestion import ingest_pdf
from app.services.rag_chain import get_rag_chain

router = APIRouter()


@router.post("/upload")
async def upload_file(file: UploadFile = File(...)):
    file_path = f"data/{file.filename}"
    print({file.filename})
    print({file_path})
    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file,buffer)
        chunks = ingest_pdf(file_path)
        print("chunking successful...")
        return {"message": "Uploaded & processed"}   

@router.post("/query")
async def query(q:str):
    rag_chain = get_rag_chain()
    response = rag_chain.invoke(q)
    return {"answer":response}