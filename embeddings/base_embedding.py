from abc import ABC, abstractmethod
from langchain_core.embeddings import Embeddings


class BaseEmbedding(ABC):
    """All embedding providers must implement this interface."""

    @abstractmethod
    def get_embedder(self) -> Embeddings:
        """Return a LangChain-compatible Embeddings instance."""
        pass

    @abstractmethod
    def get_provider_name(self) -> str:
        pass
