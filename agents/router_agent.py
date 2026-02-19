import logging
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from prompts.router_prompt import ROUTER_PROMPT
from llm.llm_factory import get_llm
from agents.rag_agent import RAGAgent
from agents.reasoning_agent import ReasoningAgent
from agents.retrieval_agent import RetrievalAgent

logger = logging.getLogger(__name__)

VALID_ROUTES = {"rag", "reasoning", "retrieval", "direct"}


class RouterAgent:
    """
    Master orchestrator agent.
    Uses an LLM to decide which sub-agent handles each query.
    No manual if/else logic — the LLM makes the routing decision.
    """

    def __init__(self, vector_store):
        self.llm = get_llm()
        self.vector_store = vector_store

        # Initialize all sub-agents
        self.agents = {
            "rag":       RAGAgent(self.llm, vector_store),
            "reasoning": ReasoningAgent(self.llm),
            "retrieval": RetrievalAgent(self.llm, vector_store),
        }

        # Router chain: LLM decides which route to take
        prompt = ChatPromptTemplate.from_template(ROUTER_PROMPT)
        self.router_chain = prompt | self.llm | StrOutputParser()

    def route(self, query: str) -> str:
        """Ask the LLM which route to use for this query."""
        raw = self.router_chain.invoke({"query": query}).strip().lower()
        # Extract the first valid route keyword found in the response
        for route in VALID_ROUTES:
            if route in raw:
                logger.info(f"[Router] Query routed to: {route}")
                return route
        logger.warning(f"[Router] Could not parse route from '{raw}', defaulting to 'rag'")
        return "rag"

    def run(self, query: str) -> str:
        """Route the query and execute the appropriate agent."""
        route = self.route(query)
        print(f"🔀 Router selected: [{route.upper()}]")

        if route == "direct":
            return self.llm.invoke(query).content

        agent = self.agents[route]
        return agent.run(query)
