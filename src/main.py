"""Console entry point for the Python AI Chatbot."""

from chatbot.chatbot import create_chatbot

MODES = {
    "1": ("Zero-Shot Prompting", "zero"),
    "2": ("One-Shot Prompting", "one"),
    "3": ("Few-Shot Prompting", "few"),
    "4": ("Basic Chat", "basic"),
}


def prompt_loop(chatbot, mode):
    """Run one menu mode until the user enters /back."""
    print("Enter /back to return to the menu.")
    while True:
        question = input("You: ").strip()
        if question.lower() == "/back":
            return
        if question:
            print(f"Bot: {chatbot.answer(question, mode)}")


def main():
    print("========== PYTHON AI CHATBOT ==========")
    try:
        chatbot = create_chatbot()
    except ValueError:
        print("Set OPENAI_API_KEY in the project .env file.")
        return

    while True:
        for choice, (label, _) in MODES.items():
            print(f"{choice}. {label}")
        exit_choice = str(len(MODES) + 1)
        print(f"{exit_choice}. Exit")
        choice = input("Enter your choice: ").strip()
        if choice == exit_choice:
            print("Bot: Goodbye!")
            return
        if choice in MODES:
            prompt_loop(chatbot, MODES[choice][1])
        else:
            print("Choose an option from the menu.")


if __name__ == "__main__":
    main()
