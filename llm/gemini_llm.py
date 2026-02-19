from langchain_google_genai import ChatGoogleGenerativeAI
from llm.base_llm import BaseLLM
from config.settings import GEMINI_API_KEY, GEMINI_MODEL, AGENT_TEMPERATURE


class GeminiLLM(BaseLLM):
    """Gemini LLM implementation."""

    def get_model(self):
        return ChatGoogleGenerativeAI(
            model=GEMINI_MODEL,
            google_api_key=GEMINI_API_KEY,
            temperature=AGENT_TEMPERATURE,
            convert_system_message_to_human=True,
        )

    def get_provider_name(self) -> str:
        return "gemini"
