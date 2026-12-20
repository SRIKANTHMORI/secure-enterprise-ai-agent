
"""
Secure Enterprise AI Assistant
Offline development version.
No API key or internet-based AI required.
"""

def get_capital(country):
    capitals = {
        "india": "New Delhi",
        "japan": "Tokyo",
        "france": "Paris",
        "usa": "Washington, D.C."
    }

    return capitals.get(
        country.lower(),
        "Capital information not available."
    )


def search_knowledge(question):
    knowledge = {
        "rag": (
            "RAG combines information retrieval "
            "with AI-generated responses."
        ),
        "agentic ai": (
            "Agentic AI uses agents that can plan "
            "tasks and use tools to achieve goals."
        ),
        "oauth": (
            "OAuth 2.0 is an authorization framework "
            "for delegated access."
        ),
        "prompt injection": (
            "Prompt injection is an attack that attempts "
            "to manipulate an AI model through malicious input."
        )
    }

    question = question.lower()

    for keyword, answer in knowledge.items():
        if keyword in question:
            return answer

    return "I could not find relevant information."


def run_agent(question):
    print("\nAgent: Analysing your request...")

    if "capital" in question.lower():
        country = question.lower().replace(
            "what is the capital of", ""
        ).replace("?", "").strip()

        result = get_capital(country)
        print("Agent tool: get_capital")

    else:
        result = search_knowledge(question)
        print("Agent tool: search_knowledge")

    return result


def main():
    print("================================")
    print(" SECURE ENTERPRISE AI ASSISTANT")
    print(" Offline Development Mode")
    print("================================")

    while True:
        question = input("\nYou: ")

        if question.lower() in ["exit", "quit"]:
            print("Assistant: Goodbye!")
            break

        if not question.strip():
            continue

        answer = run_agent(question)
        print("\nAssistant:", answer)


if __name__ == "__main__":
    main()
