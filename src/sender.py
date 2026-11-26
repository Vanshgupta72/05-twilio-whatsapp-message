"""Validated, explicitly-invoked WhatsApp message sending via Twilio."""
import re

WHATSAPP_ADDRESS = re.compile(r"^whatsapp:\+[1-9]\d{7,14}$")

def validate_whatsapp_address(value, field_name="WhatsApp address"):
    if not isinstance(value, str) or not WHATSAPP_ADDRESS.fullmatch(value.strip()):
        raise ValueError(
            f"{field_name} must use Twilio WhatsApp format, e.g. whatsapp:+14155238886."
        )
    return value.strip()

def validate_message(body):
    if not isinstance(body, str) or not body.strip():
        raise ValueError("Message body cannot be empty.")
    if len(body) > 1600:
        raise ValueError("Message body is too long (maximum 1600 characters for this example).")
    return body.strip()

def send_whatsapp_message(client, from_address, to_address, body):
    """Send one message. This function performs the external side effect."""
    sender = validate_whatsapp_address(from_address, "Sender")
    recipient = validate_whatsapp_address(to_address, "Recipient")
    message_body = validate_message(body)
    return client.messages.create(body=message_body, from_=sender, to=recipient)
