from langchain_community.document_loaders import  PyMuPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_ollama.embeddings import OllamaEmbeddings
from langchain_chroma import Chroma
from app.config import settings

def  ingest_pdf(file_path:str):
    #loading
    print("{file_path} is loading...")
    loader = PyMuPDFLoader(file_path)
    docs = loader.load()
    print("{file_path} is loading completed......")
    #chunking
    print("Chunking is started...")
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size = settings.CHUNK_SIZE,
        chunk_overlap = settings.CHUNK_OVERLAP
    )
    chunks = text_splitter.split_documents(docs)
    print("Chunking is completed......")
    #Embeddings
    print("Embeddings is started...")
    embeddings = (OllamaEmbeddings(model=settings.EMBEDDING_MODEL))
    print("Embeddings is completed......")
    
    # store in chroma db
    print("storing in chroma db is started...")
    vector = Chroma.from_documents(
        documents=docs,
        embedding=embeddings,
        persist_directory=settings.CHROMA_DIR
    )
    #vector.persist()
    print("storing in chroma db is completed......")
    return len(chunks)


