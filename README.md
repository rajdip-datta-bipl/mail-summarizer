# Gmail Daily TODO Agent (Python)

## What it does
- Reads recent Gmail messages
- Excludes bank-related emails (simple keyword blocklist)
- Uses an LLM to extract actionable tasks
- Sends one plain summary email daily
- Does **not** reply to any incoming email

## Setup
1. Create venv and install deps:
```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

2. Add OAuth credentials:
- Download OAuth Desktop client JSON from Google Cloud
- Save as `credentials.json` in this folder

3. Configure environment:
```bash
cp .env.example .env
# edit .env
```

4. First run (interactive OAuth):
```bash
python -m src.main
```
This will create `token.json`.

## Cron
Edit `cron/crontab.txt` and install:
```bash
crontab cron/crontab.txt
```