import os
from dotenv import load_dotenv

load_dotenv()

# ─── PROVIDER SWITCHES ─────────────────────────────────────────────────────────
# Change ONLY these values to switch providers. No other files need to change.
LLM_PROVIDER        = "gemini"      # "gemini" | "openai"
EMBEDDING_PROVIDER  = "gemini"      # "gemini" | "hackathon"
VECTOR_DB           = "chroma"      # "chroma" (extensible)

# ─── API KEYS ──────────────────────────────────────────────────────────────────
GEMINI_API_KEY      = os.getenv("GEMINI_API_KEY", "")
OPENAI_API_KEY      = os.getenv("OPENAI_API_KEY", "")
OPENAI_ENDPOINT     = os.getenv("OPENAI_ENDPOINT", "https://api.openai.com/v1")

# ─── MODEL NAMES ───────────────────────────────────────────────────────────────
GEMINI_MODEL = "gemini-2.0-flash"
OPENAI_MODEL        = "gpt-4o"
GEMINI_EMBED_MODEL = "models/text-embedding-004"

# ─── VECTOR STORE ──────────────────────────────────────────────────────────────
CHROMA_PERSIST_DIR  = "./chroma_db"
CHROMA_COLLECTION   = "devops_incidents"

# ─── AGENT SETTINGS ────────────────────────────────────────────────────────────
AGENT_TEMPERATURE   = 0.2
MAX_RETRIEVED_DOCS  = 5
LOG_LEVEL           = "INFO"
