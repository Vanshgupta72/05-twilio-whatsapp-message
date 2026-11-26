"""Backward-compatible entry point; sending still requires explicit --send."""
import sys
from pathlib import Path

# Add repository root when invoked as `python src/new_project.py`.
if __package__ in {None, ""}:
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from src.main import main

if __name__ == "__main__":
    raise SystemExit(main())
