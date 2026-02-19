"""
Streamlit frontend for AI DevOps Incident Assistant.

This file ONLY calls api/chat_service.py functions.
It knows nothing about LangChain, ChromaDB, or embeddings.
Replace this entire file with Angular/React without touching any core logic.

Run:
    streamlit run frontend/streamlit_app.py
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import streamlit as st
from api.chat_service import initialize, chat, ingest_incident, ingest_batch

# ─── PAGE CONFIG ──────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="AI DevOps Incident Assistant",
    page_icon="🔧",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ─── INIT (once per session) ──────────────────────────────────────────────────
@st.cache_resource(show_spinner="Initializing AI engine...")
def boot():
    initialize()
    return True

boot()

# ─── SIDEBAR ──────────────────────────────────────────────────────────────────
with st.sidebar:
    st.image("https://img.icons8.com/fluency/96/server.png", width=80)
    st.title("DevOps AI")
    st.caption("Agentic RAG Incident Assistant")
    st.divider()

    from config.settings import LLM_PROVIDER, EMBEDDING_PROVIDER, VECTOR_DB
    st.markdown("**Current Configuration**")
    st.info(f"🤖 LLM: `{LLM_PROVIDER}`\n\n"
            f"📐 Embeddings: `{EMBEDDING_PROVIDER}`\n\n"
            f"🗄️ Vector DB: `{VECTOR_DB}`")

    st.divider()
    st.markdown("**Quick Tips**")
    st.markdown("""
    - Ask about active incidents
    - Request root-cause analysis
    - Search similar past incidents
    - Ingest new incident reports
    """)

# ─── MAIN TABS ────────────────────────────────────────────────────────────────
st.title("🔧 AI DevOps Incident Assistant")
st.caption("Powered by Agentic RAG · LLM-driven routing · ChromaDB")

tab_chat, tab_ingest, tab_batch = st.tabs(["💬 Chat", "📥 Ingest Incident", "📦 Batch Ingest"])

# ─── CHAT TAB ─────────────────────────────────────────────────────────────────
with tab_chat:
    st.markdown("### Ask anything about your infrastructure incidents")

    # Conversation history
    if "messages" not in st.session_state:
        st.session_state.messages = []

    for msg in st.session_state.messages:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])

    query = st.chat_input("Describe your incident or ask a question...")

    if query:
        st.session_state.messages.append({"role": "user", "content": query})
        with st.chat_message("user"):
            st.markdown(query)

        with st.chat_message("assistant"):
            with st.spinner("🔀 Routing to best agent..."):
                result = chat(query)
            st.markdown(result["answer"])
            st.session_state.messages.append({"role": "assistant", "content": result["answer"]})

    if st.session_state.messages:
        if st.button("🗑️ Clear conversation"):
            st.session_state.messages = []
            st.rerun()

# ─── INGEST TAB ───────────────────────────────────────────────────────────────
with tab_ingest:
    st.markdown("### Add a new incident to the knowledge base")

    col1, col2 = st.columns([3, 1])
    with col1:
        incident_text = st.text_area(
            "Incident Report",
            placeholder="Paste the full incident report, post-mortem, or runbook here...",
            height=200,
        )
    with col2:
        severity = st.selectbox("Severity", ["P1 - Critical", "P2 - High", "P3 - Medium", "P4 - Low"])
        service = st.text_input("Service/Component", placeholder="e.g. payments-api")
        resolved = st.checkbox("Resolved", value=True)

    if st.button("📥 Ingest Incident", type="primary"):
        if incident_text.strip():
            with st.spinner("Embedding and storing..."):
                result = ingest_incident(
                    incident_text,
                    {
                        "severity": severity.split(" ")[0],
                        "service": service or "unknown",
                        "resolved": resolved,
                    },
                )
            st.success(f"✅ Incident stored successfully! ({result.get('chars', 0)} characters)")
        else:
            st.warning("Please enter an incident report.")

# ─── BATCH INGEST TAB ─────────────────────────────────────────────────────────
with tab_batch:
    st.markdown("### Batch ingest multiple incidents")
    st.info("Enter one incident per text area. Use the '+' button to add more.")

    if "batch_incidents" not in st.session_state:
        st.session_state.batch_incidents = [""]

    for i, _ in enumerate(st.session_state.batch_incidents):
        st.session_state.batch_incidents[i] = st.text_area(
            f"Incident {i+1}",
            value=st.session_state.batch_incidents[i],
            height=100,
            key=f"batch_{i}",
        )

    col_add, col_ingest = st.columns([1, 3])
    with col_add:
        if st.button("➕ Add another"):
            st.session_state.batch_incidents.append("")
            st.rerun()

    with col_ingest:
        if st.button("📦 Ingest All", type="primary"):
            texts = [t for t in st.session_state.batch_incidents if t.strip()]
            if texts:
                with st.spinner(f"Ingesting {len(texts)} incidents..."):
                    result = ingest_batch(texts)
                st.success(f"✅ {result.get('count', len(texts))} incidents ingested!")
                st.session_state.batch_incidents = [""]
                st.rerun()
            else:
                st.warning("No incidents to ingest.")
