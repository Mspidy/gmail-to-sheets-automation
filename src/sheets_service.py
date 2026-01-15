# sheets_service.py
import os
from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build
from config import TOKEN_FILE, SCOPES

def get_sheets_service():
    creds = None
    if os.path.exists(TOKEN_FILE):
        creds = Credentials.from_authorized_user_file(TOKEN_FILE, SCOPES)
    return build("sheets", "v4", credentials=creds)

def append_to_sheet(service, sheet_id: str, values: list, range_name="Sheet1!A:D"):
    body = {"values": values}
    service.spreadsheets().values().append(
        spreadsheetId=sheet_id,
        range=range_name,
        valueInputOption="RAW",
        body=body
    ).execute()
