import hashlib

import pytest

from ahash import AHash, ahash

PREFIX = bytes.fromhex("41486173682D3531320001")


@pytest.mark.parametrize("size", [1, 7, 71, 72, 73, 144, 1000])
def test_chunked_equals_one_shot(size: int) -> None:
    message = bytes(range(256)) * 8
    hasher = AHash()
    for start in range(0, len(message), size):
        hasher.update(message[start : start + size])
    assert hasher.hexdigest() == hashlib.sha3_512(PREFIX + message).hexdigest()


def test_mixed_types_and_empty_updates() -> None:
    hasher = AHash()
    for part in ["", "Hello ", b"", bytearray(b"World")]:
        hasher.update(part)
    assert hasher.hexdigest() == ahash("Hello World")


def test_constructor_data() -> None:
    assert AHash("abc").hexdigest() == ahash("abc")
    assert AHash(None).hexdigest() == AHash().hexdigest() == ahash("")


def test_digest_does_not_finalize() -> None:
    hasher = AHash("ab")
    assert hasher.hexdigest() == hasher.hexdigest()
    assert hasher.digest().hex() == ahash("ab")
    hasher.update("c")
    assert hasher.hexdigest() == ahash("abc")


def test_copies_are_independent() -> None:
    original = AHash("base")
    duplicate = original.copy()
    original.update("-left")
    duplicate.update("-right")
    assert original.hexdigest() == ahash("base-left")
    assert duplicate.hexdigest() == ahash("base-right")


def test_copy_preserves_subclass() -> None:
    class Custom(AHash):
        pass

    assert type(Custom("x").copy()) is Custom


def test_failed_update_leaves_state_unchanged() -> None:
    hasher = AHash("safe")
    with pytest.raises(Exception, match="expected str"):
        hasher.update(5)
    assert hasher.hexdigest() == ahash("safe")
