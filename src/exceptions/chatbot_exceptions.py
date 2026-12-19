"""User-facing errors for setup, API requests, and food ordering."""


class ChatbotError(Exception):
    """An application error safe to display to the user."""


class ConfigurationError(ChatbotError):
    """The local API configuration is missing or invalid."""


class InputError(ChatbotError):
    """The question or food-order input is invalid."""


class APIRequestError(ChatbotError):
    """The API request failed or returned no text."""
