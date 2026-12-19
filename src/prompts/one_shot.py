"""UC4 - Show the model one example answer."""

from prompts import zero_shot


def example_pair(question, answer):
    """Represent an example as a user message and its assistant reply."""
    return [
        {"role": "user", "content": question},
        {"role": "assistant", "content": answer},
    ]


def build_messages(question):
    """Place the example before the actual question."""
    example = example_pair(
        "What is a variable?",
        "A variable is a name that refers to a value.",
    )
    return example + zero_shot.build_messages(question)
