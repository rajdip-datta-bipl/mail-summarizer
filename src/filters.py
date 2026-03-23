from typing import Dict, Any, Tuple

def normalize(s: str | None) -> str:
    return (s or "").strip().lower()

def is_bank_related(email_card: Dict[str, Any], bank_blocklist: Tuple[str, ...]) -> bool:
    hay = " ".join([
        normalize(email_card.get("from")),
        normalize(email_card.get("subject")),
        normalize(email_card.get("snippet")),
    ])
    return any(k in hay for k in bank_blocklist)