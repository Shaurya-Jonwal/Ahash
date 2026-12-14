import hashlib
import os
from pathlib import Path

import pytest

from ahash import (
    MAX_CHUNK_SIZE,
    AHashConfigurationError,
    AHashFileError,
    AHashInputError,
    hash_file,
)

PREFIX = bytes.fromhex("41486173682D3531320001")


def reference(message: bytes) -> str:
    return hashlib.sha3_512(PREFIX + message).hexdigest()


@pytest.mark.parametrize("size", [0, 1, 1024, 3 * 1024 * 1024 + 17])
def test_file_matches_reference(tmp_path: Path, size: int) -> None:
    content = os.urandom(size)
    path = tmp_path / "data.bin"
    path.write_bytes(content)
    assert hash_file(path) == reference(content)
    assert path.read_bytes() == content


@pytest.mark.parametrize("chunk_size", [1, 3, 4096, 10_000, 10_001, MAX_CHUNK_SIZE])
def test_chunk_size_does_not_change_digest(tmp_path: Path, chunk_size: int) -> None:
    content = bytes(range(250)) * 40
    path = tmp_path / "data.bin"
    path.write_bytes(content)
    assert hash_file(path, chunk_size) == reference(content)


def test_path_types(tmp_path: Path) -> None:
    path = tmp_path / "data.bin"
    path.write_bytes(b"path")
    assert hash_file(str(path)) == hash_file(os.fsencode(path)) == hash_file(path)


def test_missing_file_is_chained(tmp_path: Path) -> None:
    with pytest.raises(AHashFileError) as caught:
        hash_file(tmp_path / "absent")
    assert isinstance(caught.value.__cause__, FileNotFoundError)


def test_directory_is_rejected(tmp_path: Path) -> None:
    with pytest.raises(AHashFileError):
        hash_file(tmp_path)


def test_null_byte_in_path() -> None:
    with pytest.raises(AHashFileError):
        hash_file("bad\x00path")


@pytest.mark.skipif(not hasattr(os, "mkfifo"), reason="requires FIFO support")
def test_fifo_is_rejected_without_blocking(tmp_path: Path) -> None:
    path = tmp_path / "pipe"
    os.mkfifo(path)
    with pytest.raises(AHashFileError, match="not a regular file"):
        hash_file(path)


@pytest.mark.skipif(
    not hasattr(os, "geteuid") or os.geteuid() == 0,
    reason="permission bits are not enforced for this user or platform",
)
def test_permission_denied(tmp_path: Path) -> None:
    path = tmp_path / "locked"
    path.write_bytes(b"secret")
    path.chmod(0)
    with pytest.raises(AHashFileError) as caught:
        hash_file(path)
    assert isinstance(caught.value.__cause__, PermissionError)


def test_permission_error_is_wrapped(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    def deny(*args: object, **kwargs: object) -> int:
        raise PermissionError(13, "Permission denied")

    path = tmp_path / "locked"
    path.write_bytes(b"secret")
    monkeypatch.setattr(os, "open", deny)
    with pytest.raises(AHashFileError, match="Permission denied"):
        hash_file(path)


@pytest.mark.parametrize("chunk_size", [0, -1, MAX_CHUNK_SIZE + 1, 1.5, "10", None, True])
def test_invalid_chunk_size(chunk_size: object) -> None:
    with pytest.raises(AHashConfigurationError):
        hash_file("unused", chunk_size)


@pytest.mark.parametrize("path", [0, None, 1.5, ["a"]])
def test_invalid_path_type(path: object) -> None:
    with pytest.raises(AHashInputError):
        hash_file(path)
