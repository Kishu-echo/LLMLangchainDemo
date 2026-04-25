#from langchain_community.embeddings import OllamaEmbeddings
from langchain_ollama import OllamaEmbeddings
from langchain_community.document_loaders import  PyMuPDFLoader
from langchain_community.vectorstores import FAISS 
from langchain_chroma import Chroma
from langchain_text_splitters import RecursiveCharacterTextSplitter

print('PymufPdf Loader ..............................')
pymupdf_loader = PyMuPDFLoader('attention.pdf')
documents = pymupdf_loader.load()
#print(pymupdf)

#chunking
txt_splitter = RecursiveCharacterTextSplitter(chunk_size=1000,chunk_overlap=50)
docs = txt_splitter.split_documents(documents)
#print(docs[0])

#Embeddings
embeddings=(OllamaEmbeddings(model="gemma2:2b"))
#print(embeddings)

#db=FAISS.from_documents(docs,embeddings)
#db.save_local("faiss_index")
fs_db=FAISS.load_local("faiss_index",embeddings,allow_dangerous_deserialization=True)

retriever = fs_db.as_retriever()
doc_ret_search = retriever.invoke("Similarly to other sequence transduction models")
print("FAISS ..........................")
print(doc_ret_search[0].page_content)

########### chroma DB
print("chroma ..........................")
#chroma_db = Chroma.from_documents(documents=docs,embedding=embeddings,persist_directory="./chroma_db")

db2 = Chroma(persist_directory="./chroma_db",embedding_function=embeddings)
res = db2.similarity_search("Similarly to other sequence transduction models")
print(res[0].page_content)
