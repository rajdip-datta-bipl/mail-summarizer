from __future__ import annotations

from datetime import datetime, timedelta, timezone
from typing import Any, Dict, List

from .config import SETTINGS
from .filters import is_bank_related
from .gmail_client import (
    extract_header,
    get_gmail_service,
    get_message_metadata,
    gmail_permalink,
    list_message_ids,
    send_email,
)
from .state import load_state, now_iso_utc, save_state
from .summarizer import extract_tasks
from .todo_format import format_plain_email

def build_query(lookback_hours: int) -> str:
    # Gmail supports newer_than:Xd (days). We'll use 2d to be safe.
    days = max(1, int((lookback_hours + 23) / 24))
    days = max(days, 2)

    # Include: inbox OR important OR category:primary
    # Exclude: chats
    return f"newer_than:{days}d ((in:inbox) OR (label:important) OR (category:primary)) -in:chats"

def to_email_card(msg: Dict[str, Any]) -> Dict[str, Any]:
    msg_id = msg["id"]
    return {
        "id": msg_id,
        "threadId": msg.get("threadId"),
        "from": extract_header(msg, "From") or "",
        "to": extract_header(msg, "To") or "",
        "subject": extract_header(msg, "Subject") or "",
        "date": extract_header(msg, "Date") or "",
        "snippet": msg.get("snippet", "") or "",
        "link": gmail_permalink(msg_id),
    }

def main():
    state = load_state()
    service = get_gmail_service()

    q = build_query(SETTINGS.lookback_hours)
    msg_ids = list_message_ids(service, user_id="me", q=q, max_results=SETTINGS.max_messages)

    cards: List[Dict[str, Any]] = []
    excluded_bank = 0

    for mid in msg_ids:
        meta = get_message_metadata(service, user_id="me", msg_id=mid)
        card = to_email_card(meta)

        if SETTINGS.bank_blocklist and is_bank_related(card, SETTINGS.bank_blocklist):
            excluded_bank += 1
            continue

        cards.append(card)

    # Call LLM to extract tasks
    llm_result = extract_tasks(cards) if cards else {"tasks": []}
    tasks = llm_result.get("tasks", [])
    if not isinstance(tasks, list):
        tasks = []

    stats = {"scanned": len(msg_ids), "excluded_bank": excluded_bank}

    subject = f"{SETTINGS.subject_prefix} {datetime.now().date().isoformat()}"
    body = format_plain_email(tasks, stats)

    # Send summary email to yourself (or any address you set)
    send_email(
        service,
        user_id=SETTINGS.summary_from,  # typically "me"
        to=SETTINGS.summary_to,
        subject=subject,
        body_text=body,
    )

    state.last_run_utc = now_iso_utc()
    save_state(state)

if __name__ == "__main__":
    main()