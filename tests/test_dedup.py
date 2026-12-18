from pathlib import Path
from snagline.dedup import EventDeduplicator


def test_is_duplicate_basic():
    ed = EventDeduplicator()
    payload = {"foo": "bar"}
    assert not ed.is_duplicate(payload)
    assert ed.is_duplicate(payload)


def test_is_duplicate_set_deterministic():
    ed = EventDeduplicator()
    # Sets should be deterministic regardless of internal order
    assert not ed.is_duplicate({"tags": {"a", "b"}})
    assert ed.is_duplicate({"tags": {"b", "a"}})


def test_is_duplicate_bytes():
    ed = EventDeduplicator()
    assert not ed.is_duplicate({"data": b"hello"})
    assert ed.is_duplicate({"data": b"hello"})


def test_is_duplicate_path():
    ed = EventDeduplicator()
    # Path objects should be serialized to their string representation
    assert not ed.is_duplicate({"path": Path("/tmp/test")})
    assert ed.is_duplicate({"path": Path("/tmp/test")})


def test_is_duplicate_nested():
    ed = EventDeduplicator()
    payload = {"meta": {"ids": {1, 2, 3}, "raw": b"\x00\x01"}}
    assert not ed.is_duplicate(payload)
    # Same semantic content with different set order should be caught as duplicate
    assert ed.is_duplicate({"meta": {"ids": {3, 2, 1}, "raw": b"\x00\x01"}})


def test_clear():
    ed = EventDeduplicator()
    payload = {"foo": "bar"}
    assert not ed.is_duplicate(payload)
    ed.clear()
    assert not ed.is_duplicate(payload)
