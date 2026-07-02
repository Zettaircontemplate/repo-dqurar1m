"""Tests for validators module."""

from src.utils.validators import validate_email, validate_username


class TestValidateEmail:
    def test_valid_email(self):
        assert validate_email("user@example.com") is True

    def test_invalid_email_no_at(self):
        assert validate_email("userexample.com") is False

    def test_empty_email(self):
        assert validate_email("") is False

    def test_none_email(self):
        assert validate_email(None) is False


class TestValidateUsername:
    def test_valid_username(self):
        assert validate_username("john_doe") is True

    def test_too_short(self):
        assert validate_username("ab") is False

    def test_starts_with_number(self):
        assert validate_username("1user") is False

    def test_none_username(self):
        assert validate_username(None) is False

    def test_too_long(self):
        assert validate_username("a" * 21) is False
