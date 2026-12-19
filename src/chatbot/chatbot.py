"""UC2 - Connect application configuration to the chatbot service."""

from chatbot.config import load_settings
from services.chatbot_service import ChatbotService
from services.openai_service import OpenAIService


def create_chatbot():
    """Build the chatbot using the local API configuration."""
    api_key, model = load_settings()
    if not api_key or api_key == "your_api_key_here":
        raise ValueError("Set OPENAI_API_KEY in the project .env file.")
    return ChatbotService(OpenAIService(api_key, model))
