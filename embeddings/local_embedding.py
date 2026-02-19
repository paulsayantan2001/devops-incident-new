from langchain_huggingface import HuggingFaceEmbeddings
from embeddings.base_embedding import BaseEmbedding


class LocalEmbedding(BaseEmbedding):
    """
    Free local embedding using sentence-transformers.
    No API key needed. Runs entirely on your machine.
    Model downloads automatically on first use (~90MB).
    """

    def get_embedder(self):
        return HuggingFaceEmbeddings(
            model_name="all-MiniLM-L6-v2",
            model_kwargs={"device": "cpu"},
            encode_kwargs={"normalize_embeddings": True},
        )

    def get_provider_name(self) -> str:
        return "local"