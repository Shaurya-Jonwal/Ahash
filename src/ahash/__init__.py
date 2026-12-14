"""AHash (AETHER Hash): domain-separated SHA3-512 hashing."""

from .batch import hash_many
from .constants import (
    AHASH_ALGORITHM,
    AHASH_VERSION,
    DEFAULT_CHUNK_SIZE,
    DIGEST_BITS,
    DIGEST_HEX_LENGTH,
    DIGEST_SIZE,
    MAX_CHUNK_SIZE,
)
from .core import AHash, ahash
from .exceptions import (
    AHashConfigurationError,
    AHashError,
    AHashFileError,
    AHashInputError,
)
from .file import hash_file

__version__ = AHASH_VERSION

__all__ = [
    "AHASH_ALGORITHM",
    "AHASH_VERSION",
    "DEFAULT_CHUNK_SIZE",
    "DIGEST_BITS",
    "DIGEST_HEX_LENGTH",
    "DIGEST_SIZE",
    "MAX_CHUNK_SIZE",
    "AHash",
    "AHashConfigurationError",
    "AHashError",
    "AHashFileError",
    "AHashInputError",
    "__version__",
    "ahash",
    "hash_file",
    "hash_many",
]
