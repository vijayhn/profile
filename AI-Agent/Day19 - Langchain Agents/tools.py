from langchain_core.tools import tool
import secrets
import string
import random

@tool
def current_time()->str:
    """Return the current time in YYYY-MM-DD HH:MM:SS format."""
    from datetime import datetime
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")

@tool
def generate_password(length=12):
    """Generate a secure random password."""

    characters = (
        string.ascii_letters +
        string.digits +
        string.punctuation
    )

    password = ""

    for _ in range(length):
        password += secrets.choice(characters)

    return password

@tool
def roll_dice():
    """Return a random number between 1 and 6."""

    return random.randint(1, 6)
