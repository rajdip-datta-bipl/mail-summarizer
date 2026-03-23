SYSTEM_PROMPT = """You are a task extraction assistant.
You read short email summaries and produce a clean actionable to-do list for the user.

Hard rules:
- Do NOT draft or send email replies. Only produce tasks.
- Only include tasks that require the user's action.
- Ignore marketing/newsletters/FYI unless they require action.
- If an email is a request/question directed to the user, create a task "Reply to ..." or "Provide ...".
- Prefer concise titles that start with a verb.
- If a due date/time is explicitly stated, capture it. If not explicit, omit due_date.
- Deduplicate tasks that are essentially the same.
Return STRICT JSON only.
"""

USER_PROMPT_TEMPLATE = """Extract a prioritized to-do list from these emails.

Today is {today_date}.

Return JSON with this schema:
{{
  "tasks": [
    {{
      "title": "string",
      "priority": "high|medium|low",
      "due_date": "YYYY-MM-DD or null",
      "source": {{
        "from": "string",
        "subject": "string",
        "date": "string",
        "link": "string"
      }},
      "notes": "string"
    }}
  ]
}}

Emails (JSON array):
{emails_json}
"""