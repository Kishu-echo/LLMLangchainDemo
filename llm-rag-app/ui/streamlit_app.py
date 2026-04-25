import streamlit as st
import requests

API_URL = "http://localhost:8000"

st.title("📄 RAG PDF Chat (Ollama)")

upload_file = st.file_uploader("Upload PDF",type="pdf")

if st.button("Load file") and upload_file:
    files = {"file": upload_file.getvalue()}
    requests.post(f"{API_URL}/upload", files=files)

query = st.text_input("Ask a question")

if st.button("Ask"):
    res = requests.post(f"{API_URL}/query", params={"q": query})
    st.write(res.json()["answer"])
