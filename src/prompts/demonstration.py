"""UC7 - Compare three independent requests using the same question."""

from exceptions.chatbot_exceptions import ChatbotError

QUESTION = "What is a function in Python?"
TECHNIQUES = (
    ("zero", "Zero-Shot", "The shared instructions guide the reply."),
    ("one", "One-Shot", "One example illustrates the desired length and phrasing."),
    ("few", "Few-Shot", "Three examples reinforce the short definition format."),
)


def run_demonstration(chatbot):
    """Print the actual input and generated output for each technique."""
    print(f"Model: {chatbot.openai_service.model}")
    for mode, label, explanation in TECHNIQUES:
        instructions, messages = chatbot.build_prompt(QUESTION, mode)
        count = sum(message["role"] == "assistant" for message in messages)
        print(f"\n{label} Prompting ({count} examples)")
        print(f"Instructions: {instructions}")
        for message in messages:
            print(f'{message["role"]}: {message["content"]}')
        try:
            answer = chatbot.answer(QUESTION, mode)
        except ChatbotError as error:
            print(f"Error: {error}")
            return 1
        print(f"API response: {answer}")
        print(f"Example influence: {explanation}")
    return 0
