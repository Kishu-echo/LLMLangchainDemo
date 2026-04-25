from langchain_ollama.llms import OllamaLLM
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough
from app.services.retriever import get_retriever
from app.config import settings

def format_docs(docs):
    print("format docs started ...")
    return "\n\n".join(doc.page_content for doc in docs)

def get_rag_chain():
    retriever = get_retriever()
    llm = OllamaLLM(model="llama3", base_url="http://localhost:11434")
    prompt = ChatPromptTemplate.from_template(
        """
        You are an expert assistant. Answer based only on context.
        Context:
        {context}

        Question:
        {question}
        """
    )
    print("Rag chain started ...")
    chain = (
        {
            "context": retriever ,
            "question": RunnablePassthrough()
        }
        | prompt
        | llm
        | StrOutputParser()
    )
    
    return chain
