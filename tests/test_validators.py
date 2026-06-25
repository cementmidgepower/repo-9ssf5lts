"""Tests for validators module."""

import pytest

from src.utils.validators import (
    is_strong_password,
    is_valid_email,
    is_valid_ipv4,
    is_valid_phone,
    is_valid_url,
    validate_required_fields,
)


class TestIsValidEmail:
    def test_valid(self):
        assert is_valid_email("user@example.com") is True

    def test_valid_with_dots(self):
        assert is_valid_email("first.last@example.com") is True

    def test_valid_with_plus(self):
        assert is_valid_email("user+tag@example.com") is True

    def test_missing_at(self):
        assert is_valid_email("userexample.com") is False

    def test_missing_domain(self):
        assert is_valid_email("user@") is False

    def test_missing_tld(self):
        assert is_valid_email("user@example") is False

    def test_empty(self):
        assert is_valid_email("") is False

    def test_type_error(self):
        with pytest.raises(TypeError):
            is_valid_email(123)


class TestIsValidUrl:
    def test_http(self):
        assert is_valid_url("http://example.com") is True

    def test_https(self):
        assert is_valid_url("https://example.com") is True

    def test_with_path(self):
        assert is_valid_url("https://example.com/path/to/page") is True

    def test_no_scheme(self):
        assert is_valid_url("example.com") is False

    def test_ftp(self):
        assert is_valid_url("ftp://example.com") is False

    def test_empty(self):
        assert is_valid_url("") is False

    def test_type_error(self):
        with pytest.raises(TypeError):
            is_valid_url(None)


class TestIsValidIpv4:
    def test_valid(self):
        assert is_valid_ipv4("192.168.1.1") is True

    def test_all_zeros(self):
        assert is_valid_ipv4("0.0.0.0") is True

    def test_max(self):
        assert is_valid_ipv4("255.255.255.255") is True

    def test_out_of_range(self):
        assert is_valid_ipv4("256.1.1.1") is False

    def test_too_few_octets(self):
        assert is_valid_ipv4("192.168.1") is False

    def test_leading_zeros(self):
        assert is_valid_ipv4("192.168.01.1") is False

    def test_non_numeric(self):
        assert is_valid_ipv4("abc.def.ghi.jkl") is False

    def test_empty(self):
        assert is_valid_ipv4("") is False

    def test_type_error(self):
        with pytest.raises(TypeError):
            is_valid_ipv4(192)


class TestIsStrongPassword:
    def test_strong(self):
        assert is_strong_password("Str0ng!Pass") is True

    def test_too_short(self):
        assert is_strong_password("Ab1!") is False

    def test_no_uppercase(self):
        assert is_strong_password("str0ng!pass") is False

    def test_no_lowercase(self):
        assert is_strong_password("STR0NG!PASS") is False

    def test_no_digit(self):
        assert is_strong_password("Strong!Pass") is False

    def test_no_special(self):
        assert is_strong_password("Str0ngPass1") is False

    def test_custom_min_length(self):
        assert is_strong_password("Ab1!", min_length=4) is True

    def test_type_error(self):
        with pytest.raises(TypeError):
            is_strong_password(12345678)


class TestValidateRequiredFields:
    def test_all_present(self):
        data = {"name": "Alice", "age": 30}
        assert validate_required_fields(data, ["name", "age"]) == []

    def test_missing_field(self):
        data = {"name": "Alice"}
        assert validate_required_fields(data, ["name", "age"]) == ["age"]

    def test_none_value(self):
        data = {"name": None, "age": 30}
        assert validate_required_fields(data, ["name"]) == ["name"]

    def test_empty_string(self):
        data = {"name": "", "age": 30}
        assert validate_required_fields(data, ["name"]) == ["name"]

    def test_empty_data(self):
        assert validate_required_fields({}, ["name"]) == ["name"]

    def test_no_required(self):
        assert validate_required_fields({"a": 1}, []) == []

    def test_type_error_data(self):
        with pytest.raises(TypeError):
            validate_required_fields("not a dict", ["field"])

    def test_type_error_fields(self):
        with pytest.raises(TypeError):
            validate_required_fields({}, "not a list")


class TestIsValidPhone:
    def test_basic_10_digit(self):
        assert is_valid_phone("5551234567") is True

    def test_with_dashes(self):
        assert is_valid_phone("555-123-4567") is True

    def test_with_parens(self):
        assert is_valid_phone("(555) 123-4567") is True

    def test_with_country_code(self):
        assert is_valid_phone("+1 555-123-4567") is True

    def test_with_dots(self):
        assert is_valid_phone("555.123.4567") is True

    def test_too_short(self):
        assert is_valid_phone("555123") is False

    def test_too_long(self):
        assert is_valid_phone("55512345678901") is False

    def test_with_letters(self):
        assert is_valid_phone("555-ABC-4567") is False

    def test_with_1_prefix(self):
        assert is_valid_phone("15551234567") is True

    def test_type_error(self):
        with pytest.raises(TypeError):
            is_valid_phone(5551234567)
