from typing import List, Callable
from langchain_core.embeddings import Embeddings
from embeddings.base_embedding import BaseEmbedding


class HackathonEmbeddingWrapper(Embeddings):
    """
    Wraps the hackathon-provided custom embedding function into a
    LangChain-compatible Embeddings interface.

    Usage:
        from embeddings.hackathon_embedding import HackathonEmbedding
        from my_hackathon_module import custom_embed_fn
        embedder = HackathonEmbedding(custom_embed_fn).get_embedder()
    """

    def __init__(self, embed_fn: Callable[[str], List[float]]):
        self.embed_fn = embed_fn

    def embed_documents(self, texts: List[str]) -> List[List[float]]:
        return [self.embed_fn(t) for t in texts]

    def embed_query(self, text: str) -> List[float]:
        return self.embed_fn(text)


class HackathonEmbedding(BaseEmbedding):
    """Adapter for the hackathon-provided embedding function."""

    def __init__(self, embed_fn: Callable):
        self.embed_fn = embed_fn

    def get_embedder(self) -> Embeddings:
        return HackathonEmbeddingWrapper(self.embed_fn)

    def get_provider_name(self) -> str:
        return "hackathon"
