"""UC8 - Run a single console conversation about food and the restaurant menu."""

from chatbot.chatbot import create_chatbot
from exceptions.chatbot_exceptions import ChatbotError, InputError
from services.order_service import OrderService
from utils.menu import format_menu


# UC10 - Present the exact local order total before asking for confirmation.
def checkout(order):
    if not order.cart:
        raise InputError("Add a menu item to your cart before checkout.")
    print(order.summary())
    confirmation = input("Place this demo order? Type yes to confirm: ").strip().lower()
    if confirmation == "yes":
        print(order.place_order())
    else:
        print("Checkout canceled. Your cart is still available.")


def main():
    print("========== FOOD ORDER ASSISTANT ==========")
    print("Ask about food, or type /menu to see what's available.")
    print("Try 'add 2 burger', 'remove 1 burger', or /cart.")
    print("Use /checkout to place a demo order, /order for its receipt, or /exit to quit.")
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

            # UC10 - Display the receipt from the last confirmed demo order.
            if command == "/order":
                print(order.last_receipt or "No demo order has been placed this session.")
                continue
            try:
                if command in ("/checkout", "checkout", "place order"):
                    checkout(order)
                    continue

                action, *arguments = question.split(maxsplit=1)
                action = action.lower().removeprefix("/")
                if action in ("add", "remove"):
                    details = arguments[0] if arguments else ""
                    print(order.change_quantity(action, details))
                    continue

                # UC8 - Create the API client when the first food question is asked.
                if chatbot is None:
                    chatbot = create_chatbot()
                answer = chatbot.chat(question, order.summary(), order.last_receipt)
                print(f"Bot: {answer}")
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
