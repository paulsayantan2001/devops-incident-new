ROUTER_PROMPT = """You are an intelligent routing agent for a DevOps Incident Assistant.
Analyze the user query carefully and respond with EXACTLY one word from the list below.

Routes:
- rag       : The query needs incident history context + synthesized explanation (most common)
- retrieval : The user explicitly wants to find/list similar past incidents only
- reasoning : The query requires deep root-cause analysis, multi-step diagnosis, or complex reasoning
- direct    : A general DevOps/SRE question that doesn't need historical incident data

Rules:
- If unsure, default to: rag
- Respond with ONE WORD ONLY. No explanation.

User Query: {query}

Route:"""
