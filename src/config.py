import os
from dataclasses import dataclass
from dotenv import load_dotenv

load_dotenv()

@dataclass(frozen=True)
class Settings:
    # openai_api_key: str = os.environ["OPENAI_API_KEY"]
    groq_api_key: str = os.getenv("GROQ_API_KEY", "")
    openai_model: str = os.getenv("OPENAI_MODEL", "gpt-4.1-mini")

    summary_to: str = os.environ["SUMMARY_TO"]
    summary_from: str = os.getenv("SUMMARY_FROM", "me")
    subject_prefix: str = os.getenv("SUMMARY_SUBJECT_PREFIX", "[Daily TODO]")

    lookback_hours: int = int(os.getenv("LOOKBACK_HOURS", "24"))
    max_messages: int = int(os.getenv("MAX_MESSAGES", "80"))

    bank_blocklist: list[str] = tuple(
        s.strip().lower()
        for s in os.getenv("BANK_BLOCKLIST", "").split(",")
        if s.strip()
    )

SETTINGS = Settings()