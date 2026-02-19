"""
fastapi_app.py — REST API wrapper for Angular/React frontend.

To activate:
    pip install fastapi uvicorn
    uvicorn api.fastapi_app:app --reload --port 8000

Endpoints:
    POST /chat          — Send a query, get an answer
    POST /ingest        — Ingest a new incident report
    POST /ingest/batch  — Ingest multiple incidents
    GET  /health        — Health check
"""

try:
    from fastapi import FastAPI, HTTPException
    from fastapi.middleware.cors import CORSMiddleware
    from pydantic import BaseModel
except ImportError:
    raise ImportError("Run: pip install fastapi uvicorn")

from typing import List, Optional, Dict
from api.chat_service import initialize, chat, ingest_incident, ingest_batch

app = FastAPI(
    title="AI DevOps Incident Assistant API",
    description="Agentic RAG system for DevOps incident analysis",
    version="1.0.0",
)

# Allow Angular/React dev servers to call this API
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.on_event("startup")
async def startup():
    initialize()


class ChatRequest(BaseModel):
    query: str


class IngestRequest(BaseModel):
    text: str
    metadata: Optional[Dict] = {}


class BatchIngestRequest(BaseModel):
    texts: List[str]
    metadatas: Optional[List[Dict]] = None


@app.get("/health")
def health():
    return {"status": "ok", "service": "DevOps Incident Assistant"}


@app.post("/chat")
def api_chat(req: ChatRequest):
    try:
        return chat(req.query)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/ingest")
def api_ingest(req: IngestRequest):
    try:
        return ingest_incident(req.text, req.metadata)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/ingest/batch")
def api_ingest_batch(req: BatchIngestRequest):
    try:
        return ingest_batch(req.texts, req.metadatas)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
