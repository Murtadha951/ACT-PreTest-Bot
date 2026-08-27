# -*- coding: utf-8 -*-
"""
Google Sheets integration.
Reads credentials from the GOOGLE_CREDENTIALS_JSON environment variable
(the full content of a Google service account key file, as one line of JSON).
Reads the target spreadsheet from the GOOGLE_SHEET_ID environment variable
(the long ID in the sheet's URL, between /d/ and /edit).
"""

import os
import json
import datetime
import gspread
from google.oauth2.service_account import Credentials

SCOPES = [
    "https://www.googleapis.com/auth/spreadsheets",
    "https://www.googleapis.com/auth/drive",
]

HEADERS = [
    "Date/Time",
    "Trainee Name",
    "Physics /7",
    "Technical English 1 /7",
    "Mathematics 121 /7",
    "Total /21",
    "Percentage",
]


def _get_client():
    creds_json = os.environ.get("GOOGLE_CREDENTIALS_JSON")
    if not creds_json:
        return None
    info = json.loads(creds_json)
    creds = Credentials.from_service_account_info(info, scopes=SCOPES)
    return gspread.authorize(creds)


def _get_sheet():
    sheet_id = os.environ.get("GOOGLE_SHEET_ID")
    if not sheet_id:
        return None
    client = _get_client()
    if client is None:
        return None
    spreadsheet = client.open_by_key(sheet_id)
    worksheet = spreadsheet.sheet1

    # Make sure the header row exists; if the sheet is empty, add it.
    first_row = worksheet.row_values(1)
    if not first_row:
        worksheet.append_row(HEADERS)

    return worksheet


def save_result(name, physics, english, math, total, percentage):
    """
    Append one row with a trainee's result to the Google Sheet.
    Returns True on success, False if Sheets is not configured or fails
    (the bot must keep working for the student even if this fails).
    """
    try:
        worksheet = _get_sheet()
        if worksheet is None:
            return False
        now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        worksheet.append_row(
            [now, name, physics, english, math, total, f"{percentage:.1f}%"]
        )
        return True
    except Exception as e:
        print(f"[sheets] Failed to save result: {e}")
        return False
