"""Console entry point for the Python AI Chatbot."""

from chatbot.chatbot import create_chatbot

MODES = {
    "1": ("Zero-Shot Prompting", "zero"),
    "2": ("One-Shot Prompting", "one"),
    "3": ("Few-Shot Prompting", "few"),
    "4": ("Context-Aware Chat", "context"),
}


def prompt_loop(chatbot, mode):
    """Run one menu mode until the user enters /back."""
    print("Enter /back to return to the menu.")
    if mode == "context":
        print("Enter /context to set reference text or /clear to reset the conversation.")
    while True:
        question = input("You: ").strip()
        if question.lower() == "/back":
            return
        if not question:
            continue
        if mode != "context":
            print(f"Bot: {chatbot.answer(question, mode)}")
        elif question.lower() == "/context":
            print("Enter reference text. Finish with a blank line.")
            lines = []
            while line := input():
                lines.append(line)
            chatbot.set_context("\n".join(lines).strip())
            print("Reference context updated.")
        elif question.lower() == "/clear":
            chatbot.clear_conversation()
            print("Conversation cleared.")
        else:
            print(f"Bot: {chatbot.chat(question)}")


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
