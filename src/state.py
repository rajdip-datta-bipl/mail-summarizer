import json
import os
from dataclasses import dataclass
from datetime import datetime, timezone
from typing import Optional

STATE_PATH = os.path.join("data", "state.json")

@dataclass
class State:
    last_run_utc: Optional[str] = None  # ISO8601

def load_state() -> State:
    if not os.path.exists(STATE_PATH):
        return State()
    with open(STATE_PATH, "r", encoding="utf-8") as f:
        return State(**json.load(f))

def save_state(state: State) -> None:
    os.makedirs(os.path.dirname(STATE_PATH), exist_ok=True)
    with open(STATE_PATH, "w", encoding="utf-8") as f:
        json.dump(state.__dict__, f, indent=2)

def now_iso_utc() -> str:
    return datetime.now(timezone.utc).isoformat()