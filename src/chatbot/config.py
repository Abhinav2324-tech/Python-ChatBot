"""UC1 - Load chatbot settings from the environment and project .env."""

import os
from pathlib import Path

from dotenv import load_dotenv

from exceptions.chatbot_exceptions import ConfigurationError

ENV_FILE = Path(__file__).resolve().parents[2] / ".env"
DEFAULT_MODEL = "gpt-5.4-mini"


def load_settings():
    """Return the API key and model, with shell variables taking precedence."""
    try:
        load_dotenv(ENV_FILE, encoding="utf-8-sig")
    except (OSError, UnicodeError):
        raise ConfigurationError("Could not read the project .env file.") from None
    return (
        os.getenv("OPENAI_API_KEY", "").strip(),
        os.getenv("OPENAI_MODEL", DEFAULT_MODEL).strip(),
    )
