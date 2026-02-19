from abc import ABC, abstractmethod
from langchain_core.language_models import BaseLanguageModel


class BaseLLM(ABC):
    """All LLM providers must implement this interface."""

    @abstractmethod
    def get_model(self) -> BaseLanguageModel:
        """Return a LangChain-compatible LLM instance."""
        pass

    @abstractmethod
    def get_provider_name(self) -> str:
        """Return the provider identifier string."""
        pass
