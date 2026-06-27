
import os
import shutil
from langchain_community.document_loaders import DirectoryLoader, TextLoader, PyPDFLoader 
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import Chroma
from langchain_huggingface import HuggingFaceEmbeddings

DATA_DIR      = "./data"
CHROMA_DIR    = "./chroma_db"
EMBED_MODEL   = "all-MiniLM-L6-v2"
CHUNK_SIZE    = 500
CHUNK_OVERLAP = 60


def load_documents():
    docs = []
    try:
        txt_loader = DirectoryLoader(
            DATA_DIR, glob="**/*.txt", loader_cls=TextLoader,
            loader_kwargs={"encoding": "utf-8"}, show_progress=True,
        )
        docs.extend(txt_loader.load())
    except Exception as e:
        print(f"  Warning: Could not load .txt files — {e}")
    try:
        pdf_loader = DirectoryLoader(
            DATA_DIR, glob="**/*.pdf", loader_cls=PyPDFLoader, show_progress=True,
        )
        docs.extend(pdf_loader.load())
    except Exception as e:
        print(f"  Warning: Could not load .pdf files — {e}")
    return docs


def main():
    print("\n" + "="*55)
    print("  UIU Admission Helper — Knowledge Base Builder")
    print("="*55)

    print(f"\n  Loading documents from '{DATA_DIR}' ...")
    docs = load_documents()

    if not docs:
        print(f"\n  ERROR: No documents found in '{DATA_DIR}'.")
        print("  Add .txt or .pdf files and try again.")
        return

    print(f"  Loaded {len(docs)} document(s).")

    print("\n  Splitting into chunks ...")
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=CHUNK_SIZE,
        chunk_overlap=CHUNK_OVERLAP,
        separators=["\n\n", "\n", "===", ".", " "],
    )
    chunks = splitter.split_documents(docs)
    print(f"  Created {len(chunks)} chunks.")

    print(f"\n  Loading embedding model '{EMBED_MODEL}' ...")
    print("  (First run downloads ~90MB — subsequent runs are instant)")
    embeddings = HuggingFaceEmbeddings(
        model_name=EMBED_MODEL,
        model_kwargs={"device": "cpu"},
    )

    print("\n  Building ChromaDB vector store ...")
    if os.path.exists(CHROMA_DIR):
        shutil.rmtree(CHROMA_DIR)

    Chroma.from_documents(
        documents=chunks,
        embedding=embeddings,
        persist_directory=CHROMA_DIR,
    )

    print(f"\n  Done! Knowledge base saved to '{CHROMA_DIR}'.")
    print("\n  Now start the chatbot:")
    print("    streamlit run app.py\n")
    print("="*55 + "\n")


if __name__ == "__main__":
    main()
