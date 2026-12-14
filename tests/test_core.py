import array
import ctypes
import hashlib
import mmap
from pathlib import Path

import pytest

import ahash as package
from ahash import AHash, ahash

PREFIX = bytes.fromhex("41486173682D3531320001")


def reference(message: bytes) -> str:
    return hashlib.sha3_512(PREFIX + message).hexdigest()


@pytest.mark.parametrize(
    "message",
    [b"", b"x", b"normal text", bytes(range(256)), bytes(5 * 1024 * 1024)],
    ids=["empty", "single", "text", "all-bytes", "large"],
)
def test_matches_reference(message: bytes) -> None:
    assert ahash(message) == reference(message)


@pytest.mark.parametrize("text", ["", "héllo", "日本語", "\U0001f600", "a\x00b"])
def test_strings_are_utf8(text: str) -> None:
    assert ahash(text) == reference(text.encode("utf-8"))


def test_no_unicode_normalization() -> None:
    assert ahash("é") != ahash("é")


def test_output_format() -> None:
    value = ahash("format")
    assert len(value) == 128
    assert value == value.lower()
    assert set(value) <= set("0123456789abcdef")
    assert len(AHash("format").digest()) == 64


def test_deterministic_and_distinct() -> None:
    assert ahash("same") == ahash("same")
    assert len({ahash(value) for value in ["", "\x00", "\x00\x00", "a", "A", "a "]}) == 6


def test_differs_from_plain_sha3() -> None:
    assert ahash(b"abc") != hashlib.sha3_512(b"abc").hexdigest()


@pytest.mark.parametrize(
    "data",
    [
        bytearray(b"abcd"),
        memoryview(b"abcd"),
        array.array("B", b"abcd"),
        (ctypes.c_char * 4)(*b"abcd"),
        (ctypes.c_uint32 * 1).from_buffer_copy(b"abcd"),
        memoryview(b"abcd").cast("B", (2, 2)),
        memoryview(b"abcd").cast("I"),
    ],
)
def test_bytes_like_hash_raw_bytes(data: object) -> None:
    assert ahash(data) == reference(b"abcd")


def test_mmap_input(tmp_path: Path) -> None:
    path = tmp_path / "mapped.bin"
    path.write_bytes(b"mapped data")
    with path.open("rb") as stream, mmap.mmap(stream.fileno(), 0, access=mmap.ACCESS_READ) as view:
        assert ahash(view) == reference(b"mapped data")


def test_input_buffer_is_released() -> None:
    data = bytearray(b"abc")
    ahash(data)
    data.extend(b"def")
    assert data == b"abcdef"


def test_metadata_is_consistent() -> None:
    hasher = AHash()
    assert hasher.algorithm() == package.AHASH_ALGORITHM == "AHash-S512"
    assert hasher.version() == package.AHASH_VERSION == package.__version__ == "1.0.0"
    assert hasher.digest_size() == package.DIGEST_SIZE == 64
    assert package.DIGEST_BITS == 512
    assert hasher.hex_length() == package.DIGEST_HEX_LENGTH == 128


def test_every_exported_name_exists() -> None:
    assert all(hasattr(package, name) for name in package.__all__)
