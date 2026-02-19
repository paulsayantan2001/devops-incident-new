from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from prompts.reasoning_prompt import REASONING_PROMPT


class ReasoningAgent:
    """
    Deep reasoning agent using chain-of-thought prompting.
    Used for complex root-cause analysis and multi-step incident diagnosis.
    """

    def __init__(self, llm):
        prompt = ChatPromptTemplate.from_template(REASONING_PROMPT)
        self.chain = prompt | llm | StrOutputParser()

    def run(self, query: str) -> str:
        return self.chain.invoke({"query": query})
