from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough
from prompts.rag_prompt import RAG_PROMPT


def _format_docs(docs) -> str:
    """Format retrieved documents into a readable context block."""
    if not docs:
        return "No relevant incidents found in knowledge base."
    return "\n\n---\n".join(
        [f"Incident {i+1} (metadata: {doc.metadata}):\n{doc.page_content}"
         for i, doc in enumerate(docs)]
    )


class RAGAgent:
    """
    Retrieval-Augmented Generation agent.
    Retrieves relevant past incidents, then generates a grounded answer.
    """

    def __init__(self, llm, vector_store):
        retriever = vector_store.get_retriever()
        prompt = ChatPromptTemplate.from_template(RAG_PROMPT)
        self.chain = (
            {
                "context": retriever | _format_docs,
                "question": RunnablePassthrough(),
            }
            | prompt
            | llm
            | StrOutputParser()
        )

    def run(self, query: str) -> str:
        return self.chain.invoke(query)
