# API

## Input types

Every hashing call accepts `str` (encoded as UTF-8) or a C-contiguous bytes-like object: `bytes`,
`bytearray`, `memoryview`, `array.array`, `mmap.mmap` and other buffer providers.

## `ahash(data) -> str`

Lowercase hex digest. Raises `AHashInputError`.

## `AHash(data=None)`

`data=None` creates a hasher with no input. `ahash(None)` and `update(None)` are errors.

- `update(data) -> None`: appends input. A rejected argument leaves the state unchanged.
- `digest() -> bytes`: 64 bytes.
- `hexdigest() -> str`: 128 characters.
- `copy() -> AHash`: independent state.
- `algorithm() -> str`, `version() -> str`, `digest_size() -> int`, `hex_length() -> int`.

## `hash_file(path, chunk_size=DEFAULT_CHUNK_SIZE) -> str`

`path` is `str`, `bytes` or `os.PathLike`. File descriptors are not accepted. `chunk_size` is an
`int` from 1 to `MAX_CHUNK_SIZE`.

| Error | Raised when |
| --- | --- |
| `AHashConfigurationError` | `chunk_size` is invalid |
| `AHashInputError` | `path` has an unsupported type |
| `AHashFileError` | the file is missing, unreadable, not regular, or a read fails |

`AHashFileError` messages include the path. The original `OSError` is available as `__cause__`.

## `hash_many(items) -> list[str]`

Raises `AHashInputError` if `items` is not iterable, is a single input, or contains an invalid item.
Exceptions raised by the iterator itself propagate unchanged.

## Exceptions

```
AHashError
├── AHashInputError
├── AHashFileError
└── AHashConfigurationError
```

These do not subclass `TypeError`, `ValueError` or `OSError`; catch the AHash types.
