# 🔧 AI DevOps Incident Assistant
**TCS AI Friday Hackathon** — Agentic RAG Architecture

---

## ⚡ Quick Start

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Set your API keys
cp .env.example .env
# Edit .env with your keys

# 3a. Run the Streamlit UI (recommended)
streamlit run frontend/streamlit_app.py

# 3b. OR run the CLI demo
python main.py
```

---

## 🔀 Provider Switching (ONE line changes)

| What to change | File | Old → New |
|---|---|---|
| LLM provider | `config/settings.py` | `LLM_PROVIDER = "gemini"` → `"openai"` |
| Embedding provider | `config/settings.py` | `EMBEDDING_PROVIDER = "gemini"` → `"hackathon"` |

**Nothing else changes. Zero cascade edits.**

---

## 🔌 Plugging in Hackathon Embedding

```python
# In config/settings.py:
EMBEDDING_PROVIDER = "hackathon"

# In main.py or wherever you boot:
from my_hackathon_module import custom_embed_fn
from api.chat_service import initialize
initialize(hackathon_embed_fn=custom_embed_fn)
```

---

## 🌐 Switching to Angular/React

```bash
pip install fastapi uvicorn
uvicorn api.fastapi_app:app --reload --port 8000
```

Endpoints available:
- `POST /chat` — Send a query
- `POST /ingest` — Ingest an incident
- `POST /ingest/batch` — Bulk ingest
- `GET /health` — Health check

---

## 📁 Project Structure

```
devops-incident-agent/
├── main.py                    ← CLI entry point
├── requirements.txt
├── .env.example
├── config/
│   └── settings.py            ← ALL config here (single source of truth)
├── llm/
│   ├── base_llm.py            ← Abstract interface
│   ├── gemini_llm.py          ← Gemini implementation
│   ├── openai_llm.py          ← OpenAI implementation
│   └── llm_factory.py         ← Factory (reads config, returns correct LLM)
├── embeddings/
│   ├── base_embedding.py
│   ├── gemini_embedding.py
│   ├── hackathon_embedding.py ← Drop-in for hackathon's custom embed fn
│   └── embedding_factory.py
├── vectorstore/
│   ├── vectorstore_base.py    ← Abstract interface
│   └── chroma_store.py        ← ChromaDB implementation
├── agents/
│   ├── router_agent.py        ← LLM-driven master orchestrator
│   ├── rag_agent.py           ← RAG pipeline
│   ├── reasoning_agent.py     ← Chain-of-thought reasoning
│   ├── retrieval_agent.py     ← Pure vector retrieval
│   └── embedding_agent.py     ← Ingestion handler
├── prompts/
│   ├── system_prompt.py
│   ├── router_prompt.py
│   ├── rag_prompt.py
│   └── reasoning_prompt.py
├── api/
│   ├── chat_service.py        ← Backend service layer (frontend boundary)
│   └── fastapi_app.py         ← REST API for Angular/React
└── frontend/
    └── streamlit_app.py       ← Streamlit UI (replaceable)
```

---

## 🧠 Agent Routing Logic

The Router Agent uses an LLM (not manual if/else) to decide:

| Route | When |
|---|---|
| `rag` | Query needs incident history + synthesized explanation |
| `retrieval` | User wants to find/list similar past incidents |
| `reasoning` | Complex root-cause or multi-step analysis needed |
| `direct` | General DevOps question, no history needed |

---

## 📦 Dependencies

- `langchain-core` — LangChain core (no community modules)
- `langchain-google-genai` — Gemini LLM + embeddings
- `langchain-openai` — OpenAI LLM
- `langchain-chroma` — ChromaDB integration
- `chromadb` — Vector database
- `streamlit` — Frontend UI
- `python-dotenv` — Environment variables
