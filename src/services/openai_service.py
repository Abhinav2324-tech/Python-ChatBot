"""UC2 - Request text through the OpenAI Responses API."""

from openai import OpenAI


class OpenAIService:
    """Send instruction and message sequences to the configured model."""

    def __init__(self, api_key, model):
        self.client = OpenAI(api_key=api_key, timeout=30.0, max_retries=0)
        self.model = model

    def generate(self, instructions, messages):
        response = self.client.responses.create(
            model=self.model,
            instructions=instructions,
            input=messages,
            store=False,
            max_output_tokens=500,
        )
        return response.output_text
