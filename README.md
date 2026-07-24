# LLMLangchainDemo

This project is a simple Retrieval-Augmented Generation (RAG) application for chatting with PDF documents using LangChain, FastAPI, Streamlit, Chroma, and Ollama.

## What this app does

- Upload a PDF file through a Streamlit UI
- Extract and chunk the PDF content
- Create embeddings with Ollama
- Store them in a Chroma vector database
- Query the indexed content through a FastAPI backend and receive answers from an LLM

## Project structure

- [llm-rag-app/app](llm-rag-app/app) - FastAPI backend and service layer
- [llm-rag-app/ui](llm-rag-app/ui) - Streamlit frontend
- [llm-rag-app/data](llm-rag-app/data) - Uploaded files
- [llm-rag-app/chromadb](llm-rag-app/chromadb) - Vector database storage
- [DataIngestion](DataIngestion) - Additional ingestion-related scripts
- [Embeddings](Embeddings) - Embedding helpers

## Requirements

- Python 3.10+
- Ollama installed and running locally
- Internet access to pull the required Ollama models

## Setup

1. Create and activate a virtual environment
   ```bash
   python -m venv .venv
   .venv\Scripts\activate
   ```

2. Install dependencies
   ```bash
   pip install -r requirements.txt
   ```

3. Pull the required Ollama models
   ```bash
   ollama pull gemma2:2b
   ollama pull llama3
   ```

4. Make sure Ollama is running locally on port 11434.

## Run the application

### Start the backend

From the repository root:

```bash
cd llm-rag-app
uvicorn app.main:app --reload --port 8000
```

### Start the frontend

In a second terminal:

```bash
cd llm-rag-app
streamlit run ui/streamlit_app.py
```

## Usage

1. Open the Streamlit app in your browser
2. Upload a PDF file
3. Click "Load file"
4. Ask a question about the uploaded document

## Notes

- The app currently uses the default models configured in [llm-rag-app/app/config.py](llm-rag-app/app/config.py)
- Uploaded files are stored under [llm-rag-app/data](llm-rag-app/data)
- Vector embeddings are persisted in [llm-rag-app/chromadb](llm-rag-app/chromadb)

## Technologies used

- FastAPI
- Streamlit
- LangChain
- Ollama
- Chroma
- PyMuPDF
