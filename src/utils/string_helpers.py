"""String manipulation utilities."""

from src.utils.validators import require_non_empty_string


def slugify(text: str) -> str:
    """Convert text to a URL-friendly slug."""
    if not require_non_empty_string(text):
        return ""
    import re

    slug = text.lower().strip()
    slug = re.sub(r"[^\w\s-]", "", slug)
    slug = re.sub(r"[\s_]+", "-", slug)
    slug = re.sub(r"-+", "-", slug)
    slug = slug.strip("-")
    return slug


def truncate(text: str, max_length: int = 100, suffix: str = "...") -> str:
    """Truncate text to a maximum length with a suffix."""
    if not require_non_empty_string(text):
        return ""
    if len(text) <= max_length:
        return text
    return text[: max_length - len(suffix)] + suffix


def capitalize_words(text: str) -> str:
    """Capitalize the first letter of each word."""
    if not require_non_empty_string(text):
        return ""
    return " ".join(word.capitalize() for word in text.split())


def remove_extra_whitespace(text: str) -> str:
    """Remove extra whitespace from text, keeping single spaces."""
    if not require_non_empty_string(text):
        return ""
    import re

    return re.sub(r"\s+", " ", text).strip()


def mask_string(text: str, visible_chars: int = 4, mask_char: str = "*") -> str:
    """Mask a string, showing only the last few characters."""
    if not require_non_empty_string(text):
        return ""
    if len(text) <= visible_chars:
        return text
    masked_length = len(text) - visible_chars
    return mask_char * masked_length + text[-visible_chars:]
