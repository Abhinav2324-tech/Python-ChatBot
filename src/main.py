"""UC2 - Run a basic interactive chatbot."""

from chatbot.chatbot import create_chatbot


def main():
    print("========== PYTHON AI CHATBOT ==========")
    try:
        chatbot = create_chatbot()
    except ValueError:
        print("Set OPENAI_API_KEY in the project .env file.")
        return

    while True:
        question = input("You: ").strip()
        if question.lower() == "exit":
            print("Bot: Goodbye!")
            return
        if question:
            print(f"Bot: {chatbot.answer(question)}")


if __name__ == "__main__":
    main()
