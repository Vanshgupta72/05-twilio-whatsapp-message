# WhatsApp Sender + Python Practice Projects

[![CI](https://github.com/Vanshgupta72/05-twilio-whatsapp-message/actions/workflows/ci.yml/badge.svg)](https://github.com/Vanshgupta72/05-twilio-whatsapp-message/actions/workflows/ci.yml)

This repository contains **four small Python projects** that were bundled together in the uploaded archive:

1. **Twilio WhatsApp Message Sender** — send a WhatsApp message through the Twilio API.
2. **Library Management System** — add/search/issue/return/remove books with JSON persistence.
3. **Number Pattern Toolkit** — number-theory utilities and printable console patterns.
4. **Personal Expense Tracker** — add/update/delete expenses, totals and category summaries with JSON persistence.

The WhatsApp sender is the primary project named by the repository. The other three are retained and improved as independent learning projects.

## WhatsApp sender flow

```mermaid
flowchart TD
    A[CLI arguments] --> B[Load environment configuration]
    B --> C[Validate recipient and message]
    C --> D{Explicit --send flag?}
    D -- No --> E[Dry-run preview]
    D -- Yes --> F[Create Twilio client]
    F --> G[Submit WhatsApp message]
    G --> H[Return Twilio Message SID]
    H --> I[Check delivery status in Twilio]
```

The dry-run path does not contact Twilio. A returned Message SID indicates acceptance for processing, not confirmed delivery. The library, number-pattern and expense-tracker projects are separate local learning utilities.

## Requirements

- Python 3.10+
- Twilio account, WhatsApp Sandbox or approved WhatsApp sender/recipient for live message delivery.
- Internet access only for Twilio API requests.

## Setup (PowerShell)

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
Copy-Item .env.example .env
```

Edit `.env` with your own Twilio Account SID, Auth Token and WhatsApp addresses. Keep this file private and never commit it.

Example format:

```dotenv
TWILIO_ACCOUNT_SID=AC_your_account_sid
TWILIO_AUTH_TOKEN=your_auth_token
TWILIO_WHATSAPP_FROM=whatsapp:+14155238886
TWILIO_WHATSAPP_TO=whatsapp:+919876543210
```

Use the sender assigned by your Twilio Console. A Sandbox recipient must first join your Sandbox; production WhatsApp messaging may require an approved sender, recipient consent and an approved message template depending on the conversation window and Twilio/Meta rules.

## Send a WhatsApp message

The default command is a **dry run**. It validates configuration and previews the message without contacting Twilio:

```powershell
python -m src.main --message "Hello from Python!"
```

Only send a real message when you explicitly add `--send`:

```powershell
python -m src.main --message "Hello from Python!" --send
```

Override recipient for one run:

```powershell
python -m src.main --to "whatsapp:+919876543210" --message "Test message" --send
```

Equivalent entry points:

```powershell
python send_whatsapp.py --message "Hello!" --send
python src/new_project.py --message "Hello!" --send
```

Twilio returning a Message SID means the message was accepted for processing, not necessarily delivered. Check the message status in Twilio for final delivery.

## Other included projects

### Library Management System

```powershell
python -m LIBRARY_MANAGEMENT_SYSTEM.main
```

Persistent data is written to `LIBRARY_MANAGEMENT_SYSTEM/data/books.json`. The file is ignored by Git. The example JSON file documents the schema.

### Number Pattern Toolkit

```powershell
python -m NUM_PATTERN_TOOLKIT.main
```

Includes even/odd, sum of first N integers, factorial, prime check, multiplication table, reverse/digit count, Armstrong/palindrome, Fibonacci, GCD/LCM, perfect numbers and 11 console patterns.

### Personal Expense Tracker

```powershell
python -m PERSONAL_EXPENSE_TRACKER.main
```

Persistent data is written to `PERSONAL_EXPENSE_TRACKER/data/expenses.json`. The tracker can migrate the old `[name, amount, category]` list format when it next saves.

## Run automated tests

```powershell
pytest -q
```

Tests use fake Twilio clients and temporary JSON files; they do not send messages or touch your personal runtime data.

## Security and privacy

- Credentials are read from `.env`; no credentials should be hard-coded.
- Sending requires the explicit `--send` flag to reduce accidental messages and charges.
- Send only to recipients who have consented to receive the message and comply with Twilio/WhatsApp policies and applicable law.
- Expense records and library data may contain personal information; keep runtime JSON files private and backed up.
- This is a set of local learning projects, not a hosted multi-user application.
