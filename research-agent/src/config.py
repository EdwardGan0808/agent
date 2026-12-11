import os
from pathlib import Path

from dotenv import load_dotenv
from openai import OpenAI


# =========================
# Project paths
# =========================

PROJECT_ROOT = Path(__file__).resolve().parent.parent

load_dotenv(PROJECT_ROOT / ".env")


# =========================
# Model config
# =========================

API_KEY = os.getenv("DEEPSEEK_API_KEY")
MODEL = os.getenv(
    "DEEPSEEK_MODEL",
    "deepseek-chat",
)


if not API_KEY:
    raise ValueError(
        "DEEPSEEK_API_KEY is missing."
    )


client = OpenAI(
    api_key=API_KEY,
    base_url="https://api.deepseek.com",
)