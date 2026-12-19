"""UC3 - Ask a question without providing examples."""

INSTRUCTIONS = (
    "Explain programming concepts in simple, concise language. "
    "Use one or two sentences when possible. "
    "If you are unsure about a detail, say so."
)


def build_messages(question):
    """Return the actual question as the only input message."""
    return [{"role": "user", "content": question}]
