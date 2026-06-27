import os
from dotenv import load_dotenv
from langchain_community.vectorstores import Chroma
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
from langchain_core.runnables import RunnablePassthrough
from langchain_core.output_parsers import StrOutputParser

load_dotenv()

CHROMA_DIR  = "./chroma_db"
EMBED_MODEL = "all-MiniLM-L6-v2"

SYSTEM_PROMPT = """You are the official UIU Admission Helper for United International University (UIU), Dhaka, Bangladesh.

Use ONLY the context below to answer. If the answer is not in the context, say: "I don't have that information. Please contact admission@uiu.ac.bd or call +880 9604-848848."

Keep answers clear, friendly, and accurate.

Context:
{context}

Question: {question}

Answer:"""


def get_chain():
    api_key = os.getenv("API Key Here")
    if not api_key : 
        raise ValueError("GEMINI_API_KEY not set. Add your key to rag.py")

    if not os.path.exists(CHROMA_DIR):
        raise FileNotFoundError("Knowledge base not found. Run 'python3 ingest.py' first.")

    embeddings = HuggingFaceEmbeddings(
        model_name=EMBED_MODEL,
        model_kwargs={"device": "cpu"},
    )

    vectorstore = Chroma(
        persist_directory=CHROMA_DIR,
        embedding_function=embeddings,
    )

    retriever = vectorstore.as_retriever(search_kwargs={"k": 4})

    llm = ChatGoogleGenerativeAI(
        model="gemini-2.5-flash",
        google_api_key=api_key,
        temperature=0.2,
    )

    prompt = PromptTemplate.from_template(SYSTEM_PROMPT)

    def format_docs(docs):
        return "\n\n".join(doc.page_content for doc in docs)

    chain = (
        {"context": retriever | format_docs, "question": RunnablePassthrough()}
        | prompt
        | llm
        | StrOutputParser()
    )

    return chain