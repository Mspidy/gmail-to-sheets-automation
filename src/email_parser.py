from __future__ import annotations
from typing import Dict, Any, Optional
from datetime import datetime, timezone

def get_header(headers, name: str) -> Optional[str]:
    for h in headers:
        if h.get("name", "").lower() == name.lower():
            return h.get("value")
    return None

def parse_email(message: Dict[str, Any]) -> Dict[str, Any]:
    """
    Returns dict with: from, subject, date_str, content, id
    """
    payload = message.get("payload", {})
    headers = payload.get("headers", [])

    sender = get_header(headers, "From") or ""
    subject = get_header(headers, "Subject") or ""
    date_raw = get_header(headers, "Date") or ""
    # Gmail also provides internalDate (ms since epoch)
    internal_ms = int(message.get("internalDate", "0"))
    dt = datetime.fromtimestamp(internal_ms / 1000.0, tz=timezone.utc)
    date_str = dt.isoformat()

    from src.gmail_service import extract_payload_text
    content = extract_payload_text(payload)

    return {
        "id": message.get("id"),
        "from": sender,
        "subject": subject,
        "date_str": date_str,
        "content": content.strip(),
    }
