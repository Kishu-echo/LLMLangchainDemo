class Settings:
    CHROMA_DIR = "./chromadb"
    COLLECTION_NAME = "docs"
    EMBEDDING_MODEL = "gemma2:2b"
    LLM_MODEL = "llama3"
    CHUNK_SIZE = 1000
    CHUNK_OVERLAP = 150

settings = Settings()
