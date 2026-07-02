"""Tests for string_helpers module."""

from src.utils.string_helpers import (
    capitalize_words,
    mask_string,
    remove_extra_whitespace,
    slugify,
    truncate,
)


class TestSlugify:
    def test_basic_slugify(self):
        assert slugify("Hello World") == "hello-world"

    def test_special_characters(self):
        assert slugify("Hello, World! How's it?") == "hello-world-hows-it"

    def test_multiple_spaces(self):
        assert slugify("hello   world") == "hello-world"

    def test_leading_trailing_spaces(self):
        assert slugify("  hello world  ") == "hello-world"

    def test_underscores(self):
        assert slugify("hello_world_test") == "hello-world-test"

    def test_empty_string(self):
        assert slugify("") == ""

    def test_none_input(self):
        assert slugify(None) == ""

    def test_already_slug(self):
        assert slugify("hello-world") == "hello-world"

    def test_mixed_case(self):
        assert slugify("Hello WORLD Test") == "hello-world-test"


class TestTruncate:
    def test_short_text(self):
        assert truncate("hello", 10) == "hello"

    def test_exact_length(self):
        assert truncate("hello", 5) == "hello"

    def test_truncated(self):
        assert truncate("hello world", 8) == "hello..."

    def test_custom_suffix(self):
        assert truncate("hello world", 8, "--") == "hello --"

    def test_empty_string(self):
        assert truncate("") == ""

    def test_none_input(self):
        assert truncate(None) == ""

    def test_default_max_length(self):
        short_text = "a" * 50
        assert truncate(short_text) == short_text

    def test_long_text_default(self):
        long_text = "a" * 150
        result = truncate(long_text)
        assert len(result) == 100
        assert result.endswith("...")


class TestCapitalizeWords:
    def test_basic(self):
        assert capitalize_words("hello world") == "Hello World"

    def test_already_capitalized(self):
        assert capitalize_words("Hello World") == "Hello World"

    def test_all_lowercase(self):
        assert capitalize_words("the quick brown fox") == "The Quick Brown Fox"

    def test_single_word(self):
        assert capitalize_words("hello") == "Hello"

    def test_empty_string(self):
        assert capitalize_words("") == ""

    def test_none_input(self):
        assert capitalize_words(None) == ""


class TestRemoveExtraWhitespace:
    def test_multiple_spaces(self):
        assert remove_extra_whitespace("hello   world") == "hello world"

    def test_tabs_and_newlines(self):
        assert remove_extra_whitespace("hello\t\nworld") == "hello world"

    def test_leading_trailing(self):
        assert remove_extra_whitespace("  hello  ") == "hello"

    def test_normal_text(self):
        assert remove_extra_whitespace("hello world") == "hello world"

    def test_empty_string(self):
        assert remove_extra_whitespace("") == ""

    def test_none_input(self):
        assert remove_extra_whitespace(None) == ""


class TestMaskString:
    def test_basic_mask(self):
        assert mask_string("1234567890") == "******7890"

    def test_custom_visible_chars(self):
        assert mask_string("1234567890", visible_chars=2) == "********90"

    def test_custom_mask_char(self):
        assert mask_string("1234567890", mask_char="#") == "######7890"

    def test_short_string(self):
        assert mask_string("abc", visible_chars=4) == "abc"

    def test_empty_string(self):
        assert mask_string("") == ""

    def test_none_input(self):
        assert mask_string(None) == ""
