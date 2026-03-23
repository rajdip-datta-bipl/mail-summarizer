from datetime import date
from typing import Any, Dict, List

def format_plain_email(tasks: List[Dict[str, Any]], stats: Dict[str, Any]) -> str:
    lines = []
    lines.append(f"Daily To-Do List — {date.today().isoformat()}")
    lines.append("")
    lines.append(f"Emails scanned: {stats.get('scanned', 0)}")
    lines.append(f"Emails excluded (bank filter): {stats.get('excluded_bank', 0)}")
    lines.append("")

    if not tasks:
        lines.append("No actionable tasks found for the last period.")
        return "\n".join(lines)

    # group by priority
    priority_order = ["high", "medium", "low"]
    for p in priority_order:
        group = [t for t in tasks if (t.get("priority") or "").lower() == p]
        if not group:
            continue
        lines.append(p.upper())
        for i, t in enumerate(group, 1):
            due = t.get("due_date") or ""
            due_txt = f" (due {due})" if due else ""
            src = t.get("source", {})
            subj = src.get("subject", "")
            link = src.get("link", "")
            lines.append(f"{i}. {t.get('title','').strip()}{due_txt}")
            if subj:
                lines.append(f"   Subject: {subj}")
            if link:
                lines.append(f"   Link: {link}")
            notes = (t.get("notes") or "").strip()
            if notes:
                lines.append(f"   Notes: {notes}")
        lines.append("")

    return "\n".join(lines).rstrip() + "\n"