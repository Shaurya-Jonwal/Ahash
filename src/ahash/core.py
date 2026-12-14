from __future__ import annotations

import hashlib

from .constants import (
    AHASH_ALGORITHM,
    AHASH_VERSION,
    DIGEST_HEX_LENGTH,
    DIGEST_SIZE,
    DOMAIN_PREFIX,
)
from .utils import HashInput, to_buffer


class AHash:
    """Incremental AHash-S512 hasher: SHA3-512 over a fixed domain prefix and the input."""

    __slots__ = ("_state",)

    def __init__(self, data: HashInput | None = None) -> None:
        self._state = hashlib.sha3_512(DOMAIN_PREFIX)
        if data is not None:
            self.update(data)

    def update(self, data: HashInput) -> None:
        """Absorb more input. Strings are encoded as UTF-8."""
        self._state.update(to_buffer(data))

    def digest(self) -> bytes:
        """Return the 64-byte digest of the input so far."""
        return self._state.digest()

    def hexdigest(self) -> str:
        """Return the digest of the input so far as 128 lowercase hex characters."""
        return self._state.hexdigest()

    def copy(self) -> AHash:
        """Return an independent copy of the current hashing state."""
        duplicate = type(self).__new__(type(self))
        duplicate._state = self._state.copy()
        return duplicate

    @staticmethod
    def algorithm() -> str:
        """Return the algorithm identifier."""
        return AHASH_ALGORITHM

    @staticmethod
    def version() -> str:
        """Return the AHash version."""
        return AHASH_VERSION

    @staticmethod
    def digest_size() -> int:
        """Return the digest size in bytes."""
        return DIGEST_SIZE

    @staticmethod
    def hex_length() -> int:
        """Return the length of the hexadecimal digest."""
        return DIGEST_HEX_LENGTH


def ahash(data: HashInput) -> str:
    """Return the AHash-S512 hex digest of a string or bytes-like object."""
    hasher = AHash()
    hasher.update(data)
    return hasher.hexdigest()
