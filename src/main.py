"""Console entry point for the Python AI Chatbot."""

import argparse

from chatbot.chatbot import create_chatbot
from exceptions.chatbot_exceptions import ChatbotError
from prompts.demonstration import run_demonstration

MODES = {
    "1": ("Zero-Shot Prompting", "zero"),
    "2": ("One-Shot Prompting", "one"),
    "3": ("Few-Shot Prompting", "few"),
    "4": ("Context-Aware Chat", "context"),
}


def read_context():
    print("Enter reference text. Finish with a blank line.")
    lines = []
    while line := input():
        lines.append(line)
    return "\n".join(lines).strip()


def prompt_loop(chatbot, mode):
    """Run the selected mode until the user returns to the menu."""
    print("Enter /back to return to the menu.")
    if mode == "context":
        print("Enter /context to set reference text or /clear to reset the conversation.")
    while True:
        question = input("You: ").strip()
        command = question.lower()
        if command == "/back":
            return
        if mode == "context" and command == "/context":
            chatbot.set_context(read_context())
            print("Reference context updated.")
            continue
        if mode == "context" and command == "/clear":
            chatbot.clear_conversation()
            print("Conversation cleared.")
            continue
        try:
            answer = chatbot.chat(question) if mode == "context" else chatbot.answer(question, mode)
            print(f"Bot: {answer}")
        except ChatbotError as error:
            print(f"Error: {error}")
        except Exception:
            print("Error: Unexpected failure. Try again or enter /back.")


def run_menu():
    print("========== PYTHON AI CHATBOT ==========")
    chatbot = None
    while True:
        for choice, (label, _) in MODES.items():
            print(f"{choice}. {label}")
        print("5. Exit")
        choice = input("Enter your choice: ").strip()
        if choice == "5":
            print("Bot: Goodbye!")
            return 0
        if choice not in MODES:
            print("Choose an option from the menu.")
            continue
        if chatbot is None:
            chatbot = create_chatbot()
        prompt_loop(chatbot, MODES[choice][1])


def main(argv=None):
    parser = argparse.ArgumentParser(description="Python AI Chatbot")
    parser.add_argument("--demo", action="store_true", help="run three live prompting examples")
    args = parser.parse_args(argv)
    try:
        if args.demo:
            return run_demonstration(create_chatbot())
        return run_menu()
    except (EOFError, KeyboardInterrupt):
        print("\nBot: Goodbye!")
        return 0
    except ChatbotError as error:
        print(f"Error: {error}")
        return 1
    except Exception:
        print("Error: Unexpected application failure.")
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
