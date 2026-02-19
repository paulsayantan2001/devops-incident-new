from abc import ABC, abstractmethod
from typing import List, Dict, Any, Optional


class VectorStoreBase(ABC):
    """Abstract interface for all vector store implementations."""

    @abstractmethod
    def store(self, texts: List[str], metadatas: Optional[List[Dict]] = None) -> None:
        """Store text documents with optional metadata."""
        pass

    @abstractmethod
    def similarity_search(self, query: str, k: int = 5) -> List[Any]:
        """Return k most similar documents to the query."""
        pass

    @abstractmethod
    def get_retriever(self, k: int = 5):
        """Return a LangChain-compatible retriever object."""
        pass
