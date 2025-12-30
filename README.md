# Document Q&A with Vector Search & LangChain

Full-stack RAG app that lets you upload documents (PDF, DOCX, TXT, MD), embeds them into a vector store (Chroma by default, FAISS optional), and answers questions with conversational memory and source citations.

## Project Structure
```
doc-qa-vector-app/
  backend/           # FastAPI + LangChain
  frontend/          # React (Vite + TS)
```

## Backend setup
```bash
cd backend
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
# create backend/.env
uvicorn app.main:app --reload --port 8000
```

### backend/.env example
```
OPENAI_API_KEY=YOUR_KEY
OPENAI_MODEL_NAME=gpt-4.1-mini
OPENAI_EMBEDDING_MODEL=text-embedding-3-small
VECTOR_STORE_BACKEND=chroma
VECTOR_STORE_DIR=./vector_store
BACKEND_HOST=0.0.0.0
BACKEND_PORT=8000
FRONTEND_ORIGIN=http://localhost:5173
MAX_CHUNK_SIZE=1000
CHUNK_OVERLAP=200
```

## Frontend setup
```bash
cd frontend
npm install
npm run dev
```

### frontend/.env example
```
VITE_API_BASE_URL=http://localhost:8000
```

## Usage
1) Start backend (port 8000) and frontend (port 5173).
2) Open the app, upload documents, then ask questions in chat. Answers include source citations.
3) Reset conversation to clear memory for the stored session id.

## Notes
- Chroma persistence lives under `backend/vector_store` by default; FAISS supported via env switch.
- Document metadata is stored in-memory for listing; adjust to persist if needed.
- Ensure your OpenAI key is set in backend `.env` before running.
