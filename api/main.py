from functools import lru_cache
from pathlib import Path

from fastapi import FastAPI, File, HTTPException, UploadFile
from pydantic import BaseModel

from agent.hr_agent import HRAgent
from rag.ingest import index_document
from rag.vector_store import VectorStore

app = FastAPI()
DOCUMENTS_DIR = Path("documents")
MAX_UPLOAD_BYTES = 20 * 1024 * 1024

class ChatRequest(BaseModel):
    question: str


@lru_cache
def get_agent():
    """Initialize the embedding model only when a chat or upload needs it."""
    return HRAgent()


@app.get("/")
def root():
    return {
        "message": "Enterprise HR AI Agent Running 🚀"
    }


@app.post("/chat")
def chat(request: ChatRequest):
    question = request.question.strip()
    if not question:
        raise HTTPException(status_code=422, detail="A question is required.")

    try:
        answer, sources = get_agent().ask_with_sources(question)
    except Exception as exc:
        raise HTTPException(
            status_code=503,
            detail="The HR knowledge service is not ready. Please try again shortly.",
        ) from exc

    return {
        "question": question,
        "answer": answer,
        "sources": sources,
    }


@app.get("/documents")
def documents():
    return {"documents": VectorStore().list_filenames()}


@app.post("/upload")
async def upload(file: UploadFile = File(...)):
    filename = Path(file.filename or "").name
    if not filename.lower().endswith(".pdf"):
        raise HTTPException(status_code=400, detail="Only PDF files can be uploaded.")

    content = await file.read()
    if not content:
        raise HTTPException(status_code=400, detail="The uploaded file is empty.")
    if len(content) > MAX_UPLOAD_BYTES:
        raise HTTPException(status_code=413, detail="PDFs must be 20 MB or smaller.")

    DOCUMENTS_DIR.mkdir(exist_ok=True)
    destination = DOCUMENTS_DIR / filename
    destination.write_bytes(content)

    try:
        chunks_indexed = index_document(
            destination,
            embedding_model=get_agent().retriever.embedding_model,
        )
    except Exception as exc:
        destination.unlink(missing_ok=True)
        raise HTTPException(status_code=400, detail=f"Could not index this PDF: {exc}") from exc

    return {"filename": filename, "chunks_indexed": chunks_indexed}
