from langchain_openai import ChatOpenAI
from llm.base_llm import BaseLLM
from config.settings import OPENAI_API_KEY, OPENAI_MODEL, OPENAI_ENDPOINT, AGENT_TEMPERATURE


class OpenAILLM(BaseLLM):
    """OpenAI LLM implementation. Supports custom endpoint for hackathon server."""

    def get_model(self):
        return ChatOpenAI(
            model=OPENAI_MODEL,
            api_key=OPENAI_API_KEY,
            base_url=OPENAI_ENDPOINT,
            temperature=AGENT_TEMPERATURE,
        )

    def get_provider_name(self) -> str:
        return "openai"
