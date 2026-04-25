from langchain_ollama.embeddings import OllamaEmbeddings
from langchain_chroma import Chroma
from app.config import settings

def get_retriever():
    embeddings = OllamaEmbeddings(model=settings.EMBEDDING_MODEL)
    vectordb = Chroma(
        persist_directory=settings.CHROMA_DIR,
        embedding_function=embeddings
    )
    return vectordb.as_retriever()
