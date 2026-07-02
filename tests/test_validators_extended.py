"""Extended tests for validators module - covering validate_phone and validate_password."""

from src.utils.validators import validate_password, validate_phone


class TestValidatePhone:
    def test_valid_phone_10_digits(self):
        assert validate_phone("5551234567") is True

    def test_valid_phone_with_country_code(self):
        assert validate_phone("+15551234567") is True

    def test_valid_phone_with_dashes(self):
        assert validate_phone("555-123-4567") is True

    def test_valid_phone_with_parens(self):
        assert validate_phone("(555) 123-4567") is True

    def test_invalid_phone_too_short(self):
        assert validate_phone("12345") is False

    def test_invalid_phone_letters(self):
        assert validate_phone("555-ABC-1234") is False

    def test_empty_phone(self):
        assert validate_phone("") is False

    def test_none_phone(self):
        assert validate_phone(None) is False


class TestValidatePassword:
    def test_valid_strong_password(self):
        result = validate_password("MyStr0ng!Password123")
        assert result["valid"] is True
        assert result["strength"] == "strong"

    def test_valid_medium_password(self):
        result = validate_password("MyStr0ng!Pwd")
        assert result["valid"] is True
        assert result["strength"] == "medium"

    def test_valid_weak_password(self):
        result = validate_password("Str0ng!x")
        assert result["valid"] is True
        assert result["strength"] == "weak"

    def test_too_short(self):
        result = validate_password("Ab1!")
        assert result["valid"] is False
        assert "at least 8 characters" in result["errors"][0]

    def test_missing_uppercase(self):
        result = validate_password("lowercase1!")
        assert result["valid"] is False
        assert any("uppercase" in e for e in result["errors"])

    def test_missing_lowercase(self):
        result = validate_password("UPPERCASE1!")
        assert result["valid"] is False
        assert any("lowercase" in e for e in result["errors"])

    def test_missing_digit(self):
        result = validate_password("NoDigits!Here")
        assert result["valid"] is False
        assert any("digit" in e for e in result["errors"])

    def test_missing_special_char(self):
        result = validate_password("NoSpecial1Here")
        assert result["valid"] is False
        assert any("special character" in e for e in result["errors"])

    def test_empty_password(self):
        result = validate_password("")
        assert result["valid"] is False
        assert "non-empty string" in result["errors"][0]

    def test_none_password(self):
        result = validate_password(None)
        assert result["valid"] is False
        assert "non-empty string" in result["errors"][0]
