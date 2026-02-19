"""
chat_service.py — The ONLY interface between frontend and core logic.

Streamlit calls these functions today.
To switch to Angular/React: wrap these in FastAPI endpoints (see fastapi_app.py).
Core logic never changes — only the consumer changes.
"""

import logging
from typing import Optional, Callable, List, Dict
from agents.router_agent import RouterAgent
from agents.embedding_agent import EmbeddingAgent
from embeddings.embedding_factory import get_embedder
from vectorstore.chroma_store import ChromaStore

logger = logging.getLogger(__name__)

# Singletons — initialized once at startup
_router: Optional[RouterAgent] = None
_embedding_agent: Optional[EmbeddingAgent] = None


def initialize(hackathon_embed_fn: Optional[Callable] = None) -> None:
    """
    Boot the entire system. Call once at startup.

    Args:
        hackathon_embed_fn: Optional custom embedding function from hackathon organizers.
                            Required only when EMBEDDING_PROVIDER = 'hackathon' in settings.py
    """
    global _router, _embedding_agent

    logger.info("Initializing AI DevOps Incident Assistant...")
    embedder = get_embedder(hackathon_fn=hackathon_embed_fn)
    vector_store = ChromaStore(embedder)
    _router = RouterAgent(vector_store)
    _embedding_agent = EmbeddingAgent(_router.llm, vector_store)
    logger.info("System ready.")


def chat(query: str) -> Dict:
    """
    Main entry point for all user queries.
    The router agent decides which sub-agent handles the query.

    Returns:
        dict with 'query', 'answer', and 'route' keys.
    """
    _ensure_initialized()
    answer = _router.run(query)
    return {"query": query, "answer": answer}


def ingest_incident(text: str, metadata: Optional[Dict] = None) -> Dict:
    """
    Ingest a new incident report into the vector database.

    Args:
        text: The full incident report text.
        metadata: Optional dict with keys like severity, service, resolved, date.

    Returns:
        dict with status.
    """
    _ensure_initialized()
    return _embedding_agent.ingest(text, metadata or {})


def ingest_batch(texts: List[str], metadatas: Optional[List[Dict]] = None) -> Dict:
    """Ingest multiple incident reports at once."""
    _ensure_initialized()
    return _embedding_agent.ingest_batch(texts, metadatas)


def _ensure_initialized():
    if _router is None:
        raise RuntimeError(
            "Service not initialized. Call initialize() before using chat() or ingest_incident()."
        )
