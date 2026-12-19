"""UC2 - Answer questions. UC3 - Select a prompting technique."""

from prompts import few_shot, one_shot, zero_shot

BASIC_INSTRUCTIONS = (
    "You are a helpful AI assistant. "
    "Provide clear, accurate, and easy-to-understand answers."
)

PROMPT_BUILDERS = {
    "zero": zero_shot.build_messages,
    "one": one_shot.build_messages,
    "few": few_shot.build_messages,
}


class ChatbotService:
    """Build message sequences and request a generated reply."""

    def __init__(self, openai_service):
        self.openai_service = openai_service

    def build_prompt(self, question, mode):
        """Return the instructions and messages for an independent question."""
        if mode == "basic":
            return BASIC_INSTRUCTIONS, [{"role": "user", "content": question}]
        return zero_shot.INSTRUCTIONS, PROMPT_BUILDERS[mode](question)

    def answer(self, question, mode="basic"):
        return self.openai_service.generate(*self.build_prompt(question, mode))
