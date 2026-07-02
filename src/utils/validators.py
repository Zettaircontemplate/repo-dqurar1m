"""Input validation utilities."""

import re


def validate_email(email: str) -> bool:
    """Validate an email address format."""
    if not email or not isinstance(email, str):
        return False
    pattern = r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$"
    return bool(re.match(pattern, email))


def validate_phone(phone: str) -> bool:
    """Validate a phone number format (US)."""
    if not phone or not isinstance(phone, str):
        return False
    cleaned = re.sub(r"[\s\-\(\)]", "", phone)
    pattern = r"^\+?1?\d{10}$"
    return bool(re.match(pattern, cleaned))


def validate_password(password: str) -> dict:
    """Validate password strength and return details."""
    result = {
        "valid": True,
        "errors": [],
        "strength": "weak",
    }

    if not password or not isinstance(password, str):
        result["valid"] = False
        result["errors"].append("Password must be a non-empty string")
        return result

    if len(password) < 8:
        result["valid"] = False
        result["errors"].append("Password must be at least 8 characters")

    if not re.search(r"[A-Z]", password):
        result["valid"] = False
        result["errors"].append("Password must contain an uppercase letter")

    if not re.search(r"[a-z]", password):
        result["valid"] = False
        result["errors"].append("Password must contain a lowercase letter")

    if not re.search(r"\d", password):
        result["valid"] = False
        result["errors"].append("Password must contain a digit")

    if not re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        result["valid"] = False
        result["errors"].append("Password must contain a special character")

    if result["valid"]:
        if len(password) >= 16:
            result["strength"] = "strong"
        elif len(password) >= 12:
            result["strength"] = "medium"

    return result


def validate_username(username: str) -> bool:
    """Validate a username format."""
    if not username or not isinstance(username, str):
        return False
    if len(username) < 3 or len(username) > 20:
        return False
    pattern = r"^[a-zA-Z][a-zA-Z0-9_]*$"
    return bool(re.match(pattern, username))
