"""UC1 - Console entry point."""

from chatbot.config import load_settings


def main():
    load_settings()
    print("Python AI Chatbot setup is ready.")


if __name__ == "__main__":
    main()
