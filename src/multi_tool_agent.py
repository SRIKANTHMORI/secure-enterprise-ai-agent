
from typing import TypedDict, Literal

from langgraph.graph import (
    StateGraph,
    START,
    END
)


# Shared agent state
class AgentState(TypedDict):
    question: str
    tool_used: str
    response: str


# Tool 1: Capital lookup
def capital_tool(question: str) -> str:
    capitals = {
        "india": "New Delhi",
        "japan": "Tokyo",
        "france": "Paris",
        "usa": "Washington, D.C."
    }

    for country, capital in capitals.items():
        if country in question.lower():
            return f"The capital of {country.title()} is {capital}."

    return "Country not found."


# Tool 2: Enterprise knowledge lookup
def knowledge_tool(question: str) -> str:
    knowledge = {
        "rag": "RAG retrieves external information to ground AI responses.",
        "agentic ai": "Agentic AI uses agents and tools to perform tasks.",
        "oauth": "OAuth 2.0 is an authorization framework.",
        "prompt injection": "Prompt injection attempts to manipulate AI instructions."
    }

    question = question.lower()

    for keyword, answer in knowledge.items():
        if keyword in question:
            return answer

    return "No matching knowledge found."


# Router: Decide which tool to use
def route_question(
    state: AgentState
) -> Literal["capital", "knowledge"]:

    question = state["question"].lower()

    if "capital" in question:
        return "capital"

    return "knowledge"


# Tool execution nodes
def run_capital_tool(state: AgentState):
    return {
        "tool_used": "capital_tool",
        "response": capital_tool(state["question"])
    }


def run_knowledge_tool(state: AgentState):
    return {
        "tool_used": "knowledge_tool",
        "response": knowledge_tool(state["question"])
    }


# Build workflow
builder = StateGraph(AgentState)

builder.add_node("capital", run_capital_tool)
builder.add_node("knowledge", run_knowledge_tool)

builder.add_conditional_edges(
    START,
    route_question,
    {
        "capital": "capital",
        "knowledge": "knowledge"
    }
)

builder.add_edge("capital", END)
builder.add_edge("knowledge", END)

agent = builder.compile()


# Run the agent
if __name__ == "__main__":

    questions = [
        "What is the capital of India?",
        "Explain prompt injection",
        "What is RAG?"
    ]

    for question in questions:

        result = agent.invoke({
            "question": question,
            "tool_used": "",
            "response": ""
        })

        print("\nQuestion:", question)
        print("Selected tool:", result["tool_used"])
        print("Response:", result["response"])
