from typing import List


class EmbeddingAgent:
    """
    Handles embedding operations: ingesting new incident documents
    into the vector store with metadata enrichment via LLM.
    """

    def __init__(self, llm, vector_store):
        self.llm = llm
        self.vector_store = vector_store

    def ingest(self, text: str, metadata: dict = None) -> dict:
        """Store a document in the vector database."""
        self.vector_store.store([text], [metadata or {}])
        return {"status": "ingested", "chars": len(text)}

    def ingest_batch(self, texts: List[str], metadatas: List[dict] = None) -> dict:
        """Store multiple documents."""
        metadatas = metadatas or [{}] * len(texts)
        self.vector_store.store(texts, metadatas)
        return {"status": "ingested", "count": len(texts)}
