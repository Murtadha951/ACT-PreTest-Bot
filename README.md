# ACT Pre-Test Telegram Bot

Diagnostic pre-test bot for Al-Ahsa College of Technology (ACT) — General Studies.
21 mixed questions (7 Physics 101, 7 Technical English 1, 7 Mathematics 121).
Not graded — used only to measure trainee level before teaching begins.

## Files
- `bot.py` — main bot logic
- `questions.py` — the 21 questions, choices, correct answers, subject tags
- `sheets.py` — saves each result as a row in Google Sheets
- `requirements.txt` — Python packages needed
- `render.yaml` — Render deployment blueprint (Background Worker)

## Required environment variables (set in Render, never in code)
| Variable | What it is |
|---|---|
| `BOT_TOKEN` | Telegram bot token from BotFather |
| `GOOGLE_CREDENTIALS_JSON` | Full content of the Google service account key file (JSON), on one line |
| `GOOGLE_SHEET_ID` | The ID from the results spreadsheet's URL |
| `ADMIN_IDS` | (optional) Comma-separated Telegram user IDs allowed to use `/results` |

## Commands
- `/start` — begin the pre-test
- `/cancel` — cancel a test in progress
- `/results` — (admins only, if `ADMIN_IDS` is set) shows the link to the results sheet
- `/myid` — shows your own Telegram user ID (useful for setting `ADMIN_IDS`)
