"""UC5 - Show the model three example answers."""

from prompts import one_shot


def build_messages(question):
    """Extend the one-shot example and finish with the actual question."""
    first_example = one_shot.build_messages(question)
    loop_example = one_shot.example_pair(
        "What is a loop?",
        "A loop repeats a block of instructions.",
    )
    list_example = one_shot.example_pair(
        "What is a list?",
        "A list is an ordered collection of values.",
    )
    return first_example[:-1] + loop_example + list_example + first_example[-1:]
