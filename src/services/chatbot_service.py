"""UC8 - Answer food questions using the sample menu and recent conversation."""

from exceptions.chatbot_exceptions import InputError
from prompts.food_order import INSTRUCTIONS
from utils.conversation_history import ConversationHistory
from utils.menu import format_menu


class ChatbotService:
    """Build food-order requests and remember successful exchanges."""

    def __init__(self, openai_service):
        self.openai_service = openai_service
        self.history = ConversationHistory()

    def chat(self, question, cart_summary=None, last_receipt=None):
        """Answer a food question with menu context and recent turns."""
        question = question.strip()
        if not question:
            raise InputError("Enter a question before submitting.")

        # UC8 - Supply the menu on each request so food facts stay consistent.
        instructions = f"{INSTRUCTIONS}\n\nSample restaurant menu:\n{format_menu()}"
        # UC9 - Include current cart state; earlier chat messages may show stale quantities.
        if cart_summary is not None:
            instructions += f"\n\nCurrent cart:\n{cart_summary}"
        # UC10 - Keep confirmed orders distinct from the current cart.
        if last_receipt is not None:
            instructions += f"\n\nMost recent demo order:\n{last_receipt}"
        messages = self.history.messages() + [{"role": "user", "content": question}]
        answer = self.openai_service.generate(instructions, messages)
        self.history.add_turn(question, answer)
        return answer

    def clear_conversation(self):
        self.history.clear()
