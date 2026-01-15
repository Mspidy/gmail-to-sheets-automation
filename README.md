# Gmail to Google Sheets Automation

## Project Overview
This project demonstrates how to integrate **Gmail API** and **Google Sheets API** using Python.  
The script automatically:
- Fetches unread emails from Gmail.
- Extracts key details (From, Subject, Date, Body).
- Cleans and formats the content into a professional tabular structure.
- Appends the data into a Google Sheet.
- Marks the emails as read after processing.

This assignment showcases practical use of OAuth2 authentication, API integration, and automation workflows.

---

## Features
- OAuth2 authentication with Google APIs.
- Fetch unread Gmail messages.
- Clean and structured export to Google Sheets.
- Automatic marking of emails as read.
- Logging and error handling.

---

## Setup Instructions
1. Clone the repository:
   ```bash
   git clone https://github.com/<your-username>/gmail-to-sheets-automation.git
   cd gmail-to-sheets-automation


## Token.json
    When you run the script for the first time, Google OAuth flow will ask you to log in and authorize access.

    After successful login, a file named token.json is generated automatically.

    This file contains your access token and refresh token.

Reuse:

    You don’t need to log in every time.

    The script will read token.json and refresh the access token automatically whenever it expires.

    This makes the authentication persistent across multiple runs.