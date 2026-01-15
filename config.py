# config.py

# Google Sheet configuration
SHEET_ID = "18iyVuqncc_1b9ZNBV1U3ncbnzvKfNi61ihgaFoctvSY"

SHEET_RANGE = "Sheet1!A:D"   # अगर आपकी sheet का नाम 'Sheet1' है

# Common scopes for Gmail + Sheets 
SCOPES = [ "https://www.googleapis.com/auth/gmail.modify", "https://www.googleapis.com/auth/spreadsheets" ]


# Gmail query: unread emails in inbox
GMAIL_QUERY = "in:inbox is:unread"

# State file to persist processed message IDs
STATE_FILE = "state.json"

# Token file for OAuth (auto-created on first run)
TOKEN_FILE = "token.json"

# Optional: subject filter (bonus). Set to None to disable.
SUBJECT_FILTER_CONTAINS = None  # e.g., "Invoice"

# Batch size for Gmail fetch
GMAIL_PAGE_SIZE = 50
