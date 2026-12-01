"""Contact-form rules shared by the site generator and the tests."""

NAME_MIN = 2
NAME_MAX = 80
EMAIL_MAX = 120
MESSAGE_MIN = 10
MESSAGE_MAX = 1000
EMAIL_PATTERN = r"^[^\s@]+@[^\s@]+\.[^\s@]+$"


def validate(name, email, message):
    """Return a list of error keys: name, email, message."""
    import re

    errors = []
    name = "" if name is None else str(name).strip()
    email = "" if email is None else str(email).strip()
    message = "" if message is None else str(message).strip()
    if len(name) < NAME_MIN or len(name) > NAME_MAX:
        errors.append("name")
    if not re.fullmatch(EMAIL_PATTERN, email) or len(email) > EMAIL_MAX:
        errors.append("email")
    if len(message) < MESSAGE_MIN or len(message) > MESSAGE_MAX:
        errors.append("message")
    return errors
