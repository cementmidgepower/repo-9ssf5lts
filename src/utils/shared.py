"""Shared utilities to eliminate duplicated patterns across modules."""

import re
from typing import Any, Type


def ensure_type(value: Any, expected: Type, label: str = "value") -> None:
    """Raise TypeError if value is not an instance of expected type."""
    if not isinstance(value, expected):
        raise TypeError(f"Expected {expected.__name__} for {label}")


def match_regex(value: str, pattern: str) -> bool:
    """Validate a string against a regex pattern, with type checking."""
    ensure_type(value, str, "value")
    return bool(re.match(pattern, value))
