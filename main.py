"""
main.py — CLI entry point for AI DevOps Incident Assistant.

Run the Streamlit UI instead for full experience:
    streamlit run frontend/streamlit_app.py

This CLI demo:
1. Initializes the system
2. Ingests sample incidents
3. Runs sample queries to show routing in action
"""

import logging
from config.settings import LOG_LEVEL
from api.chat_service import initialize, chat, ingest_incident

logging.basicConfig(
    level=getattr(logging, LOG_LEVEL),
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
)

SAMPLE_INCIDENTS = [
    {
        "text": (
            "P1 Incident - 2024-01-15: Production database CPU spiked to 98% causing cascading "
            "500 errors across the payment service. Root cause: unoptimized N+1 query introduced "
            "in commit abc123 during peak traffic. Resolution: rolled back deployment, added query "
            "index on orders.user_id. MTTR: 47 minutes. Impact: ~12,000 failed transactions."
        ),
        "metadata": {"severity": "P1", "service": "payments", "resolved": True},
    },
    {
        "text": (
            "P2 Incident - 2024-01-22: Kubernetes pods in auth-service OOMKilled repeatedly. "
            "Memory limit was set to 256Mi but service needed 512Mi after new JWT library added. "
            "Resolution: increased memory limit to 768Mi, added memory usage alert at 80%. "
            "MTTR: 23 minutes."
        ),
        "metadata": {"severity": "P2", "service": "auth", "resolved": True},
    },
    {
        "text": (
            "P1 Incident - 2024-02-03: Redis cluster failover caused 15-minute outage for "
            "session management. Primary node ran out of disk space due to AOF log accumulation. "
            "Resolution: cleared AOF logs, promoted replica to primary, added disk usage monitoring. "
            "MTTR: 15 minutes. Impact: all authenticated users logged out."
        ),
        "metadata": {"severity": "P1", "service": "session-store", "resolved": True},
    },
    {
        "text": (
            "P3 Incident - 2024-02-10: CI/CD pipeline failing for 3 hours due to Docker Hub "
            "rate limiting. Build images were not cached. Resolution: migrated to AWS ECR, "
            "added image caching to Dockerfile. No production impact."
        ),
        "metadata": {"severity": "P3", "service": "ci-cd", "resolved": True},
    },
]

SAMPLE_QUERIES = [
    ("Our payment service is throwing 500 errors and CPU is at 95% on the database", "rag"),
    ("Perform a detailed root-cause analysis: pods are randomly crashing every 2 hours with OOMKilled", "reasoning"),
    ("Show me all past incidents related to Redis or cache failures", "retrieval"),
    ("What is the difference between RTO and RPO?", "direct"),
]


def main():
    print("=" * 65)
    print("   AI DevOps Incident Assistant — CLI Demo")
    print("=" * 65)

    print("\n📦 Initializing system...")
    initialize()

    print("\n📥 Ingesting sample incidents into knowledge base...")
    for inc in SAMPLE_INCIDENTS:
        ingest_incident(inc["text"], inc["metadata"])
        print(f"   ✅ Stored: [{inc['metadata']['severity']}] {inc['metadata']['service']}")

    print("\n" + "=" * 65)
    print("   Running sample queries (watch the router decide!)")
    print("=" * 65)

    for query, expected_route in SAMPLE_QUERIES:
        print(f"\n{'─' * 65}")
        print(f"❓ Query: {query[:80]}...")
        print(f"   Expected route: {expected_route}")
        print()
        result = chat(query)
        print(f"\n📋 Answer:\n{result['answer'][:500]}...")
        print()

    print("\n" + "=" * 65)
    print("✅ Demo complete!")
    print("   Run the full UI:  streamlit run frontend/streamlit_app.py")
    print("=" * 65)


if __name__ == "__main__":
    main()
