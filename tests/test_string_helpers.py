"""Tests for string_helpers module."""

import pytest

from src.utils.string_helpers import (
    camel_to_snake,
    count_words,
    is_palindrome,
    reverse_string,
    snake_to_camel,
    truncate,
)


class TestReverseString:
    def test_basic(self):
        assert reverse_string("hello") == "olleh"

    def test_empty(self):
        assert reverse_string("") == ""

    def test_single_char(self):
        assert reverse_string("a") == "a"

    def test_palindrome(self):
        assert reverse_string("racecar") == "racecar"

    def test_with_spaces(self):
        assert reverse_string("hello world") == "dlrow olleh"

    def test_type_error(self):
        with pytest.raises(TypeError):
            reverse_string(123)


class TestIsPalindrome:
    def test_simple_palindrome(self):
        assert is_palindrome("racecar") is True

    def test_not_palindrome(self):
        assert is_palindrome("hello") is False

    def test_case_insensitive(self):
        assert is_palindrome("Racecar") is True

    def test_with_spaces(self):
        assert is_palindrome("nurses run") is True

    def test_empty(self):
        assert is_palindrome("") is True

    def test_single_char(self):
        assert is_palindrome("a") is True

    def test_type_error(self):
        with pytest.raises(TypeError):
            is_palindrome(None)


class TestTruncate:
    def test_no_truncation_needed(self):
        assert truncate("hi", 10) == "hi"

    def test_truncation(self):
        assert truncate("hello world", 8) == "hello..."

    def test_exact_length(self):
        assert truncate("hello", 5) == "hello"

    def test_custom_suffix(self):
        assert truncate("hello world", 8, suffix="~") == "hello w~"

    def test_max_length_shorter_than_suffix(self):
        assert truncate("hello world", 2) == "he"

    def test_zero_length(self):
        assert truncate("hello", 0) == ""

    def test_negative_length(self):
        with pytest.raises(ValueError):
            truncate("hello", -1)

    def test_type_error(self):
        with pytest.raises(TypeError):
            truncate(123, 5)


class TestCountWords:
    def test_basic(self):
        assert count_words("hello world") == 2

    def test_empty(self):
        assert count_words("") == 0

    def test_single_word(self):
        assert count_words("hello") == 1

    def test_extra_spaces(self):
        assert count_words("  hello   world  ") == 2

    def test_type_error(self):
        with pytest.raises(TypeError):
            count_words(42)


class TestSnakeToCamel:
    def test_basic(self):
        assert snake_to_camel("hello_world") == "helloWorld"

    def test_single_word(self):
        assert snake_to_camel("hello") == "hello"

    def test_multiple_parts(self):
        assert snake_to_camel("get_user_by_id") == "getUserById"

    def test_empty(self):
        assert snake_to_camel("") == ""

    def test_type_error(self):
        with pytest.raises(TypeError):
            snake_to_camel(123)


class TestCamelToSnake:
    def test_basic(self):
        assert camel_to_snake("helloWorld") == "hello_world"

    def test_single_word(self):
        assert camel_to_snake("hello") == "hello"

    def test_multiple_humps(self):
        assert camel_to_snake("getUserById") == "get_user_by_id"

    def test_empty(self):
        assert camel_to_snake("") == ""

    def test_all_lower(self):
        assert camel_to_snake("alllower") == "alllower"

    def test_type_error(self):
        with pytest.raises(TypeError):
            camel_to_snake(None)
