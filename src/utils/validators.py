"""Input validation utilities."""

import re
from typing import Callable, Iterable, TypeVar

T = TypeVar("T")


def require_non_empty_string(value: str) -> bool:
    """Check that value is a non-empty string."""
    return bool(value) and isinstance(value, str)


def validate_discount_percent(percent: float) -> None:
    """Validate that a discount percentage is between 0 and 100.

    Raises ValueError if out of range.
    """
    if not 0 <= percent <= 100:
        raise ValueError("Discount must be between 0 and 100")


def search_by_fields(
    items: Iterable[T],
    query: str,
    field_getters: list[Callable[[T], str]],
) -> list[T]:
    """Case-insensitive search across multiple string fields.

    Returns items where any field contains the query substring.
    Returns empty list for empty queries.
    """
    if not query:
        return []
    query_lower = query.lower()
    return [
        item
        for item in items
        if any(query_lower in getter(item).lower() for getter in field_getters)
    ]


def validate_email(email: str) -> bool:
    """Validate an email address format."""
    if not require_non_empty_string(email):
        return False
    pattern = r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$"
    return bool(re.match(pattern, email))


def validate_phone(phone: str) -> bool:
    """Validate a phone number format (US)."""
    if not require_non_empty_string(phone):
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

    if not require_non_empty_string(password):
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
    if not require_non_empty_string(username):
        return False
    if len(username) < 3 or len(username) > 20:
        return False
    pattern = r"^[a-zA-Z][a-zA-Z0-9_]*$"
    return bool(re.match(pattern, username))
