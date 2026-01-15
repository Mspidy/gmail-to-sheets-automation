# gmail_service.py
from __future__ import annotations
import os, base64
from typing import List, Dict, Any
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from google.auth.transport.requests import Request
from googleapiclient.discovery import build
from config import TOKEN_FILE

SCOPES = [
    "https://www.googleapis.com/auth/gmail.modify",
    "https://www.googleapis.com/auth/spreadsheets"
]

def get_gmail_service(credentials_path: str = "credentials/credentials.json"):
    creds = None
    if os.path.exists(TOKEN_FILE):
        creds = Credentials.from_authorized_user_file(TOKEN_FILE, SCOPES)
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            flow = InstalledAppFlow.from_client_secrets_file(credentials_path, SCOPES)
            creds = flow.run_local_server(port=8080, access_type="offline", prompt="consent")
        with open(TOKEN_FILE, "w") as token:
            token.write(creds.to_json())
    return build("gmail", "v1", credentials=creds)

def list_unread_messages(service, query: str = "is:unread", page_size: int = 10, max_pages: int = 1):
    messages = []
    request = service.users().messages().list(userId="me", q=query, maxResults=page_size)
    page_count = 0
    while request is not None and page_count < max_pages:
        response = request.execute()
        msgs = response.get("messages", [])
        messages.extend(msgs)
        request = service.users().messages().list_next(previous_request=request, previous_response=response)
        page_count += 1
    return messages


def get_message(service, msg_id: str) -> Dict[str, Any]:
    return service.users().messages().get(userId="me", id=msg_id, format="full").execute()

def mark_message_read(service, msg_id: str):
    service.users().messages().modify(
        userId="me",
        id=msg_id,
        body={"removeLabelIds": ["UNREAD"]}
    ).execute()

def extract_payload_text(payload: Dict[str, Any]) -> str:
    def decode_part(body):
        data = body.get("data")
        if not data:
            return ""
        return base64.urlsafe_b64decode(data.encode("UTF-8")).decode("UTF-8", errors="ignore")

    if payload.get("parts"):
        texts = []
        for part in payload["parts"]:
            mime = part.get("mimeType", "")
            body = part.get("body", {})
            if mime == "text/plain":
                texts.append(decode_part(body))
            elif mime == "text/html":
                try:
                    import html2text
                    html = decode_part(body)
                    texts.append(html2text.html2text(html))
                except Exception:
                    texts.append(decode_part(body))
        return "\n".join([t for t in texts if t]).strip()

    mime = payload.get("mimeType", "")
    body = payload.get("body", {})
    if mime == "text/plain":
        return decode_part(body)
    elif mime == "text/html":
        try:
            import html2text
            html = decode_part(body)
            return html2text.html2text(html)
        except Exception:
            return decode_part(body)
    return ""
