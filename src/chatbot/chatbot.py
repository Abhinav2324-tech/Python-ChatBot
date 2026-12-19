"""Connect application configuration to the chatbot service."""

from chatbot.config import load_settings
from exceptions.chatbot_exceptions import ConfigurationError
from services.chatbot_service import ChatbotService
from services.openai_service import OpenAIService


def create_chatbot():
    """Build the chatbot using the local API configuration."""
    api_key, model = load_settings()
    if not api_key or api_key == "your_api_key_here":
        raise ConfigurationError("Set OPENAI_API_KEY in the project .env file.")
    if not api_key.isascii() or any(not 33 <= ord(char) <= 126 for char in api_key):
        raise ConfigurationError("OPENAI_API_KEY contains an invalid character.")
    if not model or any(char.isspace() for char in model) or model == "your_model_name":
        raise ConfigurationError("Set OPENAI_MODEL to a valid model ID.")
    return ChatbotService(OpenAIService(api_key, model))
