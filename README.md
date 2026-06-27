# 🎓 UIU Admission Helper Chatbot

An AI-powered chatbot for United International University (UIU) admission queries.
Built with Python, LangChain, ChromaDB, Gemini API, and Streamlit.

---

## Stack
| Layer | Tool |
|-------|------|
| UI | Streamlit (dark theme, UIU branding) |
| Backend | Python + LangChain |
| Vector DB | ChromaDB (local, free) |
| Embeddings | HuggingFace `all-MiniLM-L6-v2` (local, free) |
| LLM | Google Gemini 1.5 Flash (free tier) |

---

## Setup (3 steps)

### 1. Install dependencies
```bash
pip install -r requirements.txt
```

### 2. Set your Gemini API key
```bash
cp .env.example .env
# Open .env and paste your key from https://aistudio.google.com
```

### 3. Build knowledge base
```bash
python ingest.py
```
This reads all files in `/data`, creates embeddings, and saves to ChromaDB.
Only needs to run once (or when you update data files).

### 4. Start the chatbot
```bash
streamlit run app.py
```
Opens at http://localhost:8501

---

## Adding More Data

Drop any `.txt` or `.pdf` files into the `/data` folder, then re-run:
```bash
python ingest.py
```

---

## Project Structure
```
uiu-admission-bot/
├── data/
│   └── uiu_admission_info.txt   # UIU knowledge base
├── chroma_db/                   # Auto-created by ingest.py
├── app.py                       # Streamlit UI
├── rag.py                       # RAG pipeline (LangChain + Gemini)
├── ingest.py                    # Document loader & embedder
├── requirements.txt
├── .env.example
└── README.md
```

---

## Contact
UIU Admission Office: admission@uiu.ac.bd | +880 9604-848848
