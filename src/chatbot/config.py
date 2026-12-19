"""UC1 - Load chatbot settings from the environment and project .env."""

import os
from pathlib import Path

from dotenv import load_dotenv

ENV_FILE = Path(__file__).resolve().parents[2] / ".env"
DEFAULT_MODEL = "gpt-5.4-mini"


def load_settings():
    """Return the API key and model, with shell variables taking precedence."""
    load_dotenv(ENV_FILE, encoding="utf-8-sig")
    return (
        os.getenv("OPENAI_API_KEY", "").strip(),
        os.getenv("OPENAI_MODEL", DEFAULT_MODEL).strip(),
    )
