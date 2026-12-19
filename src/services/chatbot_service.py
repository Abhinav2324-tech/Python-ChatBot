"""UC2 - Turn independent questions into chat responses."""

BASIC_INSTRUCTIONS = (
    "You are a helpful AI assistant. "
    "Provide clear, accurate, and easy-to-understand answers."
)


class ChatbotService:
    """Build message sequences and request a generated reply."""

    def __init__(self, openai_service):
        self.openai_service = openai_service

    def answer(self, question):
        return self.openai_service.generate(
            BASIC_INSTRUCTIONS, [{"role": "user", "content": question}]
        )
