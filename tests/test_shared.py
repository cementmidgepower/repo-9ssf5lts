"""Tests for shared utilities module."""

import pytest

from src.utils.shared import ensure_type, match_regex


class TestEnsureType:
    def test_valid_str(self):
        ensure_type("hello", str)

    def test_valid_int(self):
        ensure_type(42, int)

    def test_valid_dict(self):
        ensure_type({}, dict)

    def test_valid_list(self):
        ensure_type([], list)

    def test_invalid_str(self):
        with pytest.raises(TypeError, match="Expected str for value"):
            ensure_type(123, str)

    def test_invalid_int(self):
        with pytest.raises(TypeError, match="Expected int for n"):
            ensure_type(3.5, int, "n")

    def test_invalid_with_label(self):
        with pytest.raises(TypeError, match="Expected dict for data"):
            ensure_type("not a dict", dict, "data")

    def test_none_fails(self):
        with pytest.raises(TypeError):
            ensure_type(None, str)


class TestMatchRegex:
    def test_matching_pattern(self):
        assert match_regex("abc123", r"^[a-z]+\d+$") is True

    def test_non_matching_pattern(self):
        assert match_regex("123abc", r"^[a-z]+\d+$") is False

    def test_empty_string(self):
        assert match_regex("", r"^$") is True

    def test_type_error(self):
        with pytest.raises(TypeError):
            match_regex(123, r"\d+")
