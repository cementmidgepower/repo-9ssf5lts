"""Data validation utilities."""

import re
from typing import Any, Dict, List, Optional


def is_valid_email(email: str) -> bool:
    """Validate an email address format.

    Rejects domains with leading/trailing hyphens or consecutive dots
    to prevent validation bypass.
    """
    if not isinstance(email, str):
        raise TypeError("Expected a string")
    pattern = r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9](?:[a-zA-Z0-9-]*[a-zA-Z0-9])?(?:\.[a-zA-Z0-9](?:[a-zA-Z0-9-]*[a-zA-Z0-9])?)*\.[a-zA-Z]{2,}$"
    return bool(re.match(pattern, email))


def is_valid_url(url: str) -> bool:
    """Validate a URL format (http/https)."""
    if not isinstance(url, str):
        raise TypeError("Expected a string")
    pattern = r"^https?://[a-zA-Z0-9.-]+(?:\.[a-zA-Z]{2,})(?:/[^\s]*)?$"
    return bool(re.match(pattern, url))


def is_valid_ipv4(ip: str) -> bool:
    """Validate an IPv4 address."""
    if not isinstance(ip, str):
        raise TypeError("Expected a string")
    parts = ip.split(".")
    if len(parts) != 4:
        return False
    for part in parts:
        if not part.isdigit():
            return False
        num = int(part)
        if num < 0 or num > 255:
            return False
        if len(part) > 1 and part[0] == "0":
            return False
    return True


def is_strong_password(password: str, min_length: int = 8) -> bool:
    """Check if a password meets strength requirements."""
    if not isinstance(password, str):
        raise TypeError("Expected a string")
    if len(password) < min_length:
        return False
    has_upper = any(c.isupper() for c in password)
    has_lower = any(c.islower() for c in password)
    has_digit = any(c.isdigit() for c in password)
    has_special = any(not c.isalnum() for c in password)
    return has_upper and has_lower and has_digit and has_special


def validate_required_fields(
    data: Dict[str, Any], required_fields: List[str]
) -> List[str]:
    """Return a list of missing required fields from a dictionary."""
    if not isinstance(data, dict):
        raise TypeError("Expected a dictionary")
    if not isinstance(required_fields, list):
        raise TypeError("Expected a list of field names")
    missing = []
    for field in required_fields:
        if field not in data or data[field] is None or data[field] == "":
            missing.append(field)
    return missing


def is_valid_phone(phone: str) -> bool:
    """Validate a phone number (US format)."""
    if not isinstance(phone, str):
        raise TypeError("Expected a string")
    cleaned = re.sub(r"[\s\-\(\)\.]", "", phone)
    if cleaned.startswith("+1"):
        cleaned = cleaned[2:]
    elif cleaned.startswith("1") and len(cleaned) == 11:
        cleaned = cleaned[1:]
    return len(cleaned) == 10 and cleaned.isdigit()
