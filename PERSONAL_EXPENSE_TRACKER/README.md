# Personal Expense Tracker

A local CLI expense tracker with JSON persistence.

## Features
- Add, view, update and delete expenses.
- Calculate total spending and category summaries.
- Search by category (case-insensitive).
- Validate names, categories, positive finite amounts and unique IDs.
- Migrate original `[name, amount, category]` JSON records on load.
- Atomic file replacement and in-memory rollback if a save fails.

## Run from repository root
```powershell
python -m PERSONAL_EXPENSE_TRACKER.main
```

Runtime data: `data/expenses.json` (ignored by Git). Currency display is INR in the CLI.
