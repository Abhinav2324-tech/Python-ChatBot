"""UC6 - Keep recent complete turns in memory for the current session."""

from collections import deque


class ConversationHistory:
    """Store up to six user-and-assistant exchanges."""

    def __init__(self, max_turns=6):
        self.turns = deque(maxlen=max_turns)

    def add_turn(self, question, answer):
        self.turns.append((question, answer))

    def messages(self):
        messages = []
        for question, answer in self.turns:
            messages.extend(
                [
                    {"role": "user", "content": question},
                    {"role": "assistant", "content": answer},
                ]
            )
        return messages

    def clear(self):
        self.turns.clear()
