from langchain_google_genai import GoogleGenerativeAIEmbeddings
from embeddings.base_embedding import BaseEmbedding
from config.settings import GEMINI_API_KEY


class GeminiEmbedding(BaseEmbedding):
    def get_embedder(self):
        return GoogleGenerativeAIEmbeddings(
            model="models/text-embedding-004",
            google_api_key=GEMINI_API_KEY,
        )

    def get_provider_name(self) -> str:
        return "gemini"