from __future__ import annotations

import os
import stat
from typing import Union

from .constants import DEFAULT_CHUNK_SIZE, MAX_CHUNK_SIZE
from .core import AHash
from .exceptions import AHashConfigurationError, AHashFileError, AHashInputError

FilePath = Union[str, bytes, "os.PathLike[str]", "os.PathLike[bytes]"]


def _validate_chunk_size(chunk_size: object) -> None:
    if isinstance(chunk_size, bool) or not isinstance(chunk_size, int):
        raise AHashConfigurationError(f"chunk_size must be an int, not {type(chunk_size).__name__}")
    if not 1 <= chunk_size <= MAX_CHUNK_SIZE:
        raise AHashConfigurationError(f"chunk_size must be between 1 and {MAX_CHUNK_SIZE}")


def _open_without_blocking(path: str, flags: int) -> int:
    return os.open(path, flags | getattr(os, "O_NONBLOCK", 0))


def hash_file(path: FilePath, chunk_size: int = DEFAULT_CHUNK_SIZE) -> str:
    """Return the AHash-S512 hex digest of a regular file, read in chunks."""
    _validate_chunk_size(chunk_size)
    try:
        filesystem_path = os.fspath(path)
    except TypeError as error:
        raise AHashInputError(
            f"path must be str, bytes or os.PathLike, not {type(path).__name__}"
        ) from error

    hasher = AHash()
    buffer = bytearray(chunk_size)
    view = memoryview(buffer)
    try:
        with open(filesystem_path, "rb", buffering=0, opener=_open_without_blocking) as stream:
            if not stat.S_ISREG(os.fstat(stream.fileno()).st_mode):
                raise AHashFileError(f"not a regular file: {filesystem_path!r}")
            while True:
                count = stream.readinto(buffer)
                if count is None:
                    raise AHashFileError(f"read would block: {filesystem_path!r}")
                if count == 0:
                    break
                hasher.update(view[:count])
    except (OSError, ValueError) as error:
        reason = getattr(error, "strerror", None) or "invalid path or read failure"
        raise AHashFileError(f"cannot hash {filesystem_path!r}: {reason}") from error
    return hasher.hexdigest()
