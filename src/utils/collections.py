"""Collection and data structure utilities."""

from typing import Any, Callable, Dict, List, Optional, TypeVar

T = TypeVar("T")


def flatten(nested: List) -> List:
    """Flatten a nested list into a single-level list."""
    result = []
    for item in nested:
        if isinstance(item, list):
            result.extend(flatten(item))
        else:
            result.append(item)
    return result


def chunk(lst: List[T], size: int) -> List[List[T]]:
    """Split a list into chunks of the given size."""
    if size <= 0:
        raise ValueError("Chunk size must be positive")
    return [lst[i : i + size] for i in range(0, len(lst), size)]


def unique(lst: List) -> List:
    """Return unique elements preserving order."""
    seen = set()
    result = []
    for item in lst:
        if item not in seen:
            seen.add(item)
            result.append(item)
    return result


def group_by(lst: List[T], key_fn: Callable[[T], Any]) -> Dict[Any, List[T]]:
    """Group list elements by a key function."""
    groups: Dict[Any, List[T]] = {}
    for item in lst:
        key = key_fn(item)
        if key not in groups:
            groups[key] = []
        groups[key].append(item)
    return groups


def deep_merge(base: Dict, override: Dict) -> Dict:
    """Deep merge two dictionaries; override takes precedence."""
    result = base.copy()
    for key, value in override.items():
        if key in result and isinstance(result[key], dict) and isinstance(value, dict):
            result[key] = deep_merge(result[key], value)
        else:
            result[key] = value
    return result


def pluck(lst: List[Dict], key: str) -> List:
    """Extract a single key's value from each dict in a list."""
    return [item.get(key) for item in lst]


def compact(lst: List) -> List:
    """Remove None and falsy values from a list."""
    return [item for item in lst if item]


def invert_dict(d: Dict) -> Dict:
    """Swap keys and values in a dictionary."""
    return {v: k for k, v in d.items()}


def find(lst: List[T], predicate: Callable[[T], bool]) -> Optional[T]:
    """Return the first element matching the predicate, or None."""
    for item in lst:
        if predicate(item):
            return item
    return None
