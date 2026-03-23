import json
from datetime import date
from typing import Any, Dict, List

# from openai import OpenAI
from tenacity import retry, stop_after_attempt, wait_exponential

from .config import SETTINGS
from .prompt import SYSTEM_PROMPT, USER_PROMPT_TEMPLATE

from groq import Groq

client = Groq(api_key=SETTINGS.groq_api_key)

#client = OpenAI(api_key=SETTINGS.openai_api_key)

@retry(stop=stop_after_attempt(3), wait=wait_exponential(min=1, max=8))
def extract_tasks(email_cards: List[Dict[str, Any]]) -> Dict[str, Any]:
    user_prompt = USER_PROMPT_TEMPLATE.format(
        today_date=date.today().isoformat(),
        emails_json=json.dumps(email_cards, ensure_ascii=False),
    )

    resp = client.chat.completions.create(
        model=SETTINGS.openai_model,
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": user_prompt},
        ],
        temperature=0.2,
    )

    content = resp.choices[0].message.content.strip()
    
    try:
        return json.loads(content)
    except json.JSONDecodeError:
        # If JSON parsing fails, return empty tasks list
        return {"tasks": []}