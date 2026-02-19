from config.settings import LLM_PROVIDER
from llm.gemini_llm import GeminiLLM
from llm.openai_llm import OpenAILLM

_REGISTRY = {
    "gemini": GeminiLLM,
    "openai": OpenAILLM,
}


def get_llm():
    """
    Return configured LLM instance.
    To switch providers: change LLM_PROVIDER in config/settings.py only.
    """
    cls = _REGISTRY.get(LLM_PROVIDER)
    if not cls:
        raise ValueError(
            f"Unknown LLM provider: '{LLM_PROVIDER}'. "
            f"Available: {list(_REGISTRY.keys())}"
        )
    return cls().get_model()
