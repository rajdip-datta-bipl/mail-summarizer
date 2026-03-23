import base64
import os
from email.mime.text import MIMEText
from typing import Any, Dict, List, Optional

from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build

SCOPES = [
    "https://www.googleapis.com/auth/gmail.readonly",
    "https://www.googleapis.com/auth/gmail.send",
]

def get_gmail_service():
    creds = None
    if os.path.exists("token.json"):
        creds = Credentials.from_authorized_user_file("token.json", SCOPES)
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            flow = InstalledAppFlow.from_client_secrets_file("credentials.json", SCOPES)
            creds = flow.run_local_server(port=0)
        with open("token.json", "w", encoding="utf-8") as token:
            token.write(creds.to_json())
    return build("gmail", "v1", credentials=creds)

def list_message_ids(service, user_id: str, q: str, max_results: int) -> List[str]:
    resp = service.users().messages().list(userId=user_id, q=q, maxResults=max_results).execute()
    msgs = resp.get("messages", [])
    return [m["id"] for m in msgs]

def get_message_metadata(service, user_id: str, msg_id: str) -> Dict[str, Any]:
    # metadata format avoids downloading full body; we use headers + snippet
    return service.users().messages().get(
        userId=user_id,
        id=msg_id,
        format="metadata",
        metadataHeaders=["From", "To", "Subject", "Date", "Reply-To", "List-Id"],
    ).execute()

def extract_header(msg: Dict[str, Any], name: str) -> Optional[str]:
    for h in msg.get("payload", {}).get("headers", []):
        if h.get("name", "").lower() == name.lower():
            return h.get("value")
    return None

def gmail_permalink(msg_id: str) -> str:
    # Works for most Gmail web UI; thread view is typical
    return f"https://mail.google.com/mail/u/0/#inbox/{msg_id}"

def send_email(service, user_id: str, to: str, subject: str, body_text: str) -> str:
    message = MIMEText(body_text, "plain", "utf-8")
    message["to"] = to
    message["subject"] = subject

    raw = base64.urlsafe_b64encode(message.as_bytes()).decode("utf-8")
    sent = service.users().messages().send(userId=user_id, body={"raw": raw}).execute()
    return sent["id"]