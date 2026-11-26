# Library Management System

A console-based OOP library application with JSON persistence.

## Features
- Add books with unique positive IDs; validate titles/authors.
- List and search books by exact title (case-insensitive).
- Issue and return available copies; duplicate titles can represent multiple copies.
- Remove a matching book and persist changes atomically.
- Detect malformed data and duplicate IDs during load.

## Run from repository root
```powershell
python -m LIBRARY_MANAGEMENT_SYSTEM.main
```

Runtime data: `data/books.json` (ignored by Git). `data/books.example.json` shows the JSON shape.
