"""Load Twilio configuration from a project-local .env file."""
import os
from dotenv import load_dotenv
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
load_dotenv(PROJECT_ROOT / ".env")

def get_whatsapp_addresses():
    """Return optional address defaults; CLI flags may supply either value."""
    return {
        "TWILIO_WHATSAPP_FROM": os.getenv("TWILIO_WHATSAPP_FROM", "").strip(),
        "TWILIO_WHATSAPP_TO": os.getenv("TWILIO_WHATSAPP_TO", "").strip(),
    }

def get_twilio_credentials():
    required = ("TWILIO_ACCOUNT_SID", "TWILIO_AUTH_TOKEN")
    values = {key: os.getenv(key, "").strip() for key in required}
    missing = [key for key, value in values.items() if not value]
    if missing:
        raise RuntimeError(
            "Missing Twilio credentials: " + ", ".join(missing)
            + ". Add them to your local .env file."
        )
    return values
