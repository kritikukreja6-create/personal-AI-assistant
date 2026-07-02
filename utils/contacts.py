"""
Store WhatsApp contacts here.
Format: "name": "phone_number_with_country_code"
Example: India numbers start with +91
"""

CONTACTS = {
    "Mummy ❤️": "+9196435 05549",
    "Papa❤️": "+9185889 79608",
    
}

def get_number(name: str) -> str | None:
    """Returns phone number for a contact name"""
    name = name.lower().strip()
    return CONTACTS.get(name)