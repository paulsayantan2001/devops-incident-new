from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from config.settings import MAX_RETRIEVED_DOCS


RETRIEVAL_SUMMARIZE_PROMPT = """You are a DevOps incident retrieval assistant.
The following are the most similar past incidents found in the knowledge base.
Present them clearly and concisely with key details for each.

Similar Incidents Found:
{incidents}

Query: {query}

Formatted Summary:"""


class RetrievalAgent:
    """
    Retrieves similar past incidents from the vector store
    and formats them for the user.
    """

    def __init__(self, llm, vector_store):
        self.llm = llm
        self.vector_store = vector_store
        prompt = ChatPromptTemplate.from_template(RETRIEVAL_SUMMARIZE_PROMPT)
        self.chain = prompt | llm | StrOutputParser()

    def run(self, query: str) -> str:
        docs = self.vector_store.similarity_search(query, k=MAX_RETRIEVED_DOCS)
        if not docs:
            return "No similar incidents found in the knowledge base. Try ingesting some incident reports first."
        incidents_text = "\n\n---\n".join(
            [f"Incident {i+1}:\n{doc.page_content}" for i, doc in enumerate(docs)]
        )
        return self.chain.invoke({"incidents": incidents_text, "query": query})
