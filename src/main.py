import logging
from src.gmail_service import get_gmail_service, list_unread_messages, get_message, mark_message_read, extract_payload_text
from src.sheets_service import get_sheets_service, append_to_sheet
from config import SHEET_ID

# Logging setup
logging.basicConfig(
    level=logging.DEBUG,
    format="%(asctime)s - %(levelname)s - %(message)s",
    handlers=[
        logging.FileHandler("app.log"),   # logs file 
        logging.StreamHandler()           # terminal for
    ]
)

def main():
    try:
        logging.info("🚀 Starting Gmail → Sheets sync process...")

        gmail = get_gmail_service()
        logging.info(" Gmail service initialized.")

        sheets = get_sheets_service()
        logging.info(" Sheets service initialized.")

        # सिर्फ पहले page के unread emails fetch करें (avoid infinite loop)
        messages = list_unread_messages(gmail, query="is:unread", page_size=10)
        logging.info(f"Found {len(messages)} unread messages.")

        rows = []
        for msg in messages:
            full_msg = get_message(gmail, msg["id"])
            headers = full_msg["payload"]["headers"]

            from_email = next((h["value"] for h in headers if h["name"] == "From"), "")
            subject = next((h["value"] for h in headers if h["name"] == "Subject"), "")
            date = next((h["value"] for h in headers if h["name"] == "Date"), "")
            content = extract_payload_text(full_msg["payload"])

            row = [from_email, subject, date, content]
            rows.append(row)
            logging.debug(f"Prepared row: {row}")

        logging.debug(f"Rows prepared: {rows}")

        if rows:
            append_to_sheet(sheets, SHEET_ID, rows, range_name="Sheet1!A:D")
            logging.info(f" {len(rows)} emails appended to Google Sheet.")

            for msg in messages:
                mark_message_read(gmail, msg["id"])
            logging.info(" All emails marked as read.")
        else:
            logging.info("No unread emails found.")

    except Exception as e:
        logging.error("Error while processing", exc_info=True)

if __name__ == "__main__":
    main()
