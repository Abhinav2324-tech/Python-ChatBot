"""UC8 - Run a single console conversation about food and the restaurant menu."""

from chatbot.chatbot import create_chatbot
from exceptions.chatbot_exceptions import ChatbotError
from services.order_service import OrderService
from utils.menu import format_menu


def main():
    print("========== FOOD ORDER ASSISTANT ==========")
    print("Ask about food, or type /menu to see what's available.")
    print("Try 'add 2 burger', 'remove 1 burger', or /cart. Type /exit to quit.")
    order = OrderService()
    chatbot = None

    try:
        while True:
            question = input("You: ").strip()
            command = question.lower()
            if command == "/exit":
                break
            if command == "/menu":
                print(format_menu())
                continue
            # UC9 - Handle cart actions locally without calling OpenAI.
            if command == "/cart":
                print(order.summary())
                continue
            if command == "/clear":
                if chatbot is not None:
                    chatbot.clear_conversation()
                print("Conversation cleared.")
                continue
            if not question:
                print("Enter a question before submitting.")
                continue

            try:
                action, *arguments = question.split(maxsplit=1)
                action = action.lower().removeprefix("/")
                if action in ("add", "remove"):
                    details = arguments[0] if arguments else ""
                    print(order.change_quantity(action, details))
                    continue

                # UC8 - Create the API client when the first food question is asked.
                if chatbot is None:
                    chatbot = create_chatbot()
                print(f"Bot: {chatbot.chat(question, order.summary())}")
            except ChatbotError as error:
                print(f"Error: {error}")
            except Exception:
                print("Error: Unexpected failure. Try again or enter /exit.")
    except (EOFError, KeyboardInterrupt):
        pass

    print("Bot: Goodbye!")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
