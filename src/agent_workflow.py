
from typing import TypedDict
from langgraph.graph import StateGraph, START, END


# Define the workflow state
class AgentState(TypedDict):
    question: str
    response: str


# First workflow node
def process_question(state: AgentState):
    question = state["question"].lower()

    if "rag" in question:
        response = (
            "RAG retrieves relevant external information "
            "to help an AI model answer questions."
        )

    elif "agentic ai" in question:
        response = (
            "Agentic AI uses agents, tools and workflows "
            "to perform tasks."
        )

    elif "prompt injection" in question:
        response = (
            "Prompt injection is an attack that attempts "
            "to manipulate an AI system using malicious input."
        )

    else:
        response = "I don't have an answer yet."

    return {"response": response}


# Build the graph
builder = StateGraph(AgentState)

builder.add_node("process_question", process_question)

builder.add_edge(START, "process_question")
builder.add_edge("process_question", END)

agent = builder.compile()


# Execute the workflow
if __name__ == "__main__":
    result = agent.invoke({
        "question": "What is Agentic AI?",
        "response": ""
    })

    print("Question:", "What is Agentic AI?")
    print("Agent response:", result["response"])
