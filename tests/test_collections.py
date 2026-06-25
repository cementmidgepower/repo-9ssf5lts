"""Tests for collections module."""

import pytest

from src.utils.collections import (
    chunk,
    compact,
    deep_merge,
    find,
    flatten,
    group_by,
    invert_dict,
    pluck,
    unique,
)


class TestFlatten:
    def test_nested(self):
        assert flatten([1, [2, 3], [4, [5, 6]]]) == [1, 2, 3, 4, 5, 6]

    def test_already_flat(self):
        assert flatten([1, 2, 3]) == [1, 2, 3]

    def test_empty(self):
        assert flatten([]) == []

    def test_deeply_nested(self):
        assert flatten([[[1]], [[2]], [[3]]]) == [1, 2, 3]

    def test_mixed_types(self):
        assert flatten([1, "a", [2, "b"]]) == [1, "a", 2, "b"]


class TestChunk:
    def test_even_split(self):
        assert chunk([1, 2, 3, 4], 2) == [[1, 2], [3, 4]]

    def test_uneven_split(self):
        assert chunk([1, 2, 3, 4, 5], 2) == [[1, 2], [3, 4], [5]]

    def test_single_chunk(self):
        assert chunk([1, 2, 3], 5) == [[1, 2, 3]]

    def test_size_one(self):
        assert chunk([1, 2, 3], 1) == [[1], [2], [3]]

    def test_empty(self):
        assert chunk([], 3) == []

    def test_invalid_size(self):
        with pytest.raises(ValueError):
            chunk([1, 2], 0)

    def test_negative_size(self):
        with pytest.raises(ValueError):
            chunk([1, 2], -1)


class TestUnique:
    def test_duplicates(self):
        assert unique([1, 2, 2, 3, 3, 3]) == [1, 2, 3]

    def test_no_duplicates(self):
        assert unique([1, 2, 3]) == [1, 2, 3]

    def test_empty(self):
        assert unique([]) == []

    def test_preserves_order(self):
        assert unique([3, 1, 2, 1, 3]) == [3, 1, 2]

    def test_strings(self):
        assert unique(["a", "b", "a", "c"]) == ["a", "b", "c"]


class TestGroupBy:
    def test_by_length(self):
        result = group_by(["hi", "hey", "hello", "yo"], len)
        assert result == {2: ["hi", "yo"], 3: ["hey"], 5: ["hello"]}

    def test_empty(self):
        assert group_by([], len) == {}

    def test_by_key(self):
        items = [{"type": "a", "v": 1}, {"type": "b", "v": 2}, {"type": "a", "v": 3}]
        result = group_by(items, lambda x: x["type"])
        assert len(result["a"]) == 2
        assert len(result["b"]) == 1

    def test_single_group(self):
        result = group_by([1, 2, 3], lambda x: "all")
        assert result == {"all": [1, 2, 3]}


class TestDeepMerge:
    def test_simple(self):
        assert deep_merge({"a": 1}, {"b": 2}) == {"a": 1, "b": 2}

    def test_override(self):
        assert deep_merge({"a": 1}, {"a": 2}) == {"a": 2}

    def test_nested(self):
        base = {"a": {"b": 1, "c": 2}}
        override = {"a": {"c": 3, "d": 4}}
        result = deep_merge(base, override)
        assert result == {"a": {"b": 1, "c": 3, "d": 4}}

    def test_empty_base(self):
        assert deep_merge({}, {"a": 1}) == {"a": 1}

    def test_empty_override(self):
        assert deep_merge({"a": 1}, {}) == {"a": 1}

    def test_nested_override_with_non_dict(self):
        base = {"a": {"b": 1}}
        override = {"a": "replaced"}
        assert deep_merge(base, override) == {"a": "replaced"}


class TestPluck:
    def test_basic(self):
        items = [{"name": "Alice"}, {"name": "Bob"}]
        assert pluck(items, "name") == ["Alice", "Bob"]

    def test_missing_key(self):
        items = [{"name": "Alice"}, {"age": 30}]
        assert pluck(items, "name") == ["Alice", None]

    def test_empty(self):
        assert pluck([], "name") == []


class TestCompact:
    def test_removes_falsy(self):
        assert compact([0, 1, None, 2, "", 3, False]) == [1, 2, 3]

    def test_all_truthy(self):
        assert compact([1, "a", True]) == [1, "a", True]

    def test_all_falsy(self):
        assert compact([0, None, "", False]) == []

    def test_empty(self):
        assert compact([]) == []


class TestInvertDict:
    def test_basic(self):
        assert invert_dict({"a": 1, "b": 2}) == {1: "a", 2: "b"}

    def test_empty(self):
        assert invert_dict({}) == {}

    def test_string_values(self):
        assert invert_dict({"x": "y"}) == {"y": "x"}


class TestFind:
    def test_found(self):
        assert find([1, 2, 3, 4], lambda x: x > 2) == 3

    def test_not_found(self):
        assert find([1, 2, 3], lambda x: x > 5) is None

    def test_empty(self):
        assert find([], lambda x: True) is None

    def test_first_match(self):
        assert find([1, 2, 3, 4], lambda x: x % 2 == 0) == 2
