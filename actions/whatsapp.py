"""
WhatsApp automation — send messages to contacts.
"""

import webbrowser
import urllib.parse
from utils.contacts import get_number

def send_whatsapp(person_name: str, message: str) -> str:
    """Send WhatsApp message to a contact"""
    number = get_number(person_name.lower())

    if not number:
        return f"I don't have {person_name}'s number saved Kriti! Add it to contacts.py!"

    # Clean the number
    number = number.replace("+", "").replace(" ", "")
    encoded_message = urllib.parse.quote(message)
    url = f"https://wa.me/{number}?text={encoded_message}"
    webbrowser.open(url)
    return f"Opening WhatsApp to message {person_name} bestie! 💌"