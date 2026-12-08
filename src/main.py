"""CLI for sending a WhatsApp message using Twilio."""
import argparse
from .config import get_whatsapp_addresses, get_twilio_credentials
from .sender import send_whatsapp_message, validate_message

DEFAULT_MESSAGE = "Hello! This is an automated WhatsApp message from Python."

def build_parser():
    parser = argparse.ArgumentParser(
        description="Send a WhatsApp message using Twilio. Dry-run is the default."
    )
    parser.add_argument("--message", default=DEFAULT_MESSAGE, help="Message body.")
    parser.add_argument("--to", help="Recipient, e.g. whatsapp:+919876543210.")
    parser.add_argument("--from", dest="from_address", help="Twilio WhatsApp sender.")
    parser.add_argument(
        "--send", action="store_true",
        help="Actually submit the message to Twilio. Without this flag, only validate and preview."
    )
    return parser

def main():
    args = build_parser().parse_args()
    try:
        addresses = get_whatsapp_addresses()
        recipient = args.to or addresses["TWILIO_WHATSAPP_TO"]
        sender = args.from_address or addresses["TWILIO_WHATSAPP_FROM"]
        if not sender or not recipient:
            raise RuntimeError(
                "WhatsApp sender and recipient are required. Set TWILIO_WHATSAPP_FROM/"
                "TWILIO_WHATSAPP_TO in .env or pass --from/--to."
            )
        body = validate_message(args.message)
        if not args.send:
            from .sender import validate_whatsapp_address
            validate_whatsapp_address(sender, "Sender")
            validate_whatsapp_address(recipient, "Recipient")
            print("DRY RUN — no WhatsApp message was sent.")
            print(f"From: {sender}")
            print(f"To:   {recipient}")
            print(f"Body: {body}")
            print("Add --send when you are ready to submit this message through Twilio.")
            return 0

        try:
            from twilio.rest import Client
        except ImportError as exc:
            raise RuntimeError("Twilio SDK is not installed. Run `pip install -r requirements.txt`.") from exc
        credentials = get_twilio_credentials()
        client = Client(credentials["TWILIO_ACCOUNT_SID"], credentials["TWILIO_AUTH_TOKEN"])
        try:
            message = send_whatsapp_message(client, sender, recipient, body)
        except Exception as exc:
            # SDK/provider errors can contain sensitive response data; never echo them.
            print(
                f"Twilio request failed ({type(exc).__name__}). "
                "Check your local Twilio console for details."
            )
            return 1
        sid = getattr(message, "sid", "unknown")
        print(f"Message submitted to Twilio. Message SID: {sid}")
        print("Delivery is asynchronous; check the Twilio message status for final delivery.")
        return 0
    except (RuntimeError, ValueError) as exc:
        print(f"Configuration/input error: {exc}")
        return 2
    except Exception as exc:
        # Provider exceptions may include request metadata; avoid echoing it to the terminal.
        print(f"Twilio request failed ({type(exc).__name__}). Check your local Twilio console for details.")
        return 1

if __name__ == "__main__":
    raise SystemExit(main())
