from typing import Callable, Optional
from config.settings import EMBEDDING_PROVIDER


def get_embedder(hackathon_fn: Optional[Callable] = None):
    """
    Return configured embedder instance.
    To switch providers: change EMBEDDING_PROVIDER in config/settings.py.
    To use hackathon embedding: set EMBEDDING_PROVIDER='hackathon' and pass hackathon_fn.
    """
    if EMBEDDING_PROVIDER == "gemini":
        from embeddings.gemini_embedding import GeminiEmbedding
        return GeminiEmbedding().get_embedder()

    elif EMBEDDING_PROVIDER == "hackathon":
        if hackathon_fn is None:
            raise ValueError(
                "EMBEDDING_PROVIDER is 'hackathon' but no hackathon_fn was passed. "
                "Call initialize(hackathon_embed_fn=your_fn) in chat_service.py."
            )
        from embeddings.hackathon_embedding import HackathonEmbedding
        return HackathonEmbedding(hackathon_fn).get_embedder()

    else:
        raise ValueError(
            f"Unknown embedding provider: '{EMBEDDING_PROVIDER}'. "
            "Available: 'gemini', 'hackathon'"
        )
