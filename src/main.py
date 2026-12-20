
"""
Secure Enterprise AI Agent
Project: Initial application foundation
"""

def generate_response(name: str) -> str:
    """Generate a basic welcome response."""
    return (
        f"Hello {name}! "
        "Welcome to Secure Enterprise AI Agent."
    )


def main():
    user_name = "Enterprise AI Security Architect"
    response = generate_response(user_name)
    print(response)


if __name__ == "__main__":
    main()
