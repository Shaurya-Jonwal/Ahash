# Architecture

## Definition

For a byte string `M`:

```
D          = 41486173682D3531320001 (11 bytes)
AHash512(M) = SHA3-512(D || M)
```

`D` is the ASCII text `AHash-512` followed by the bytes `00 01`. Note that the text inside the prefix
is `AHash-512`, while the algorithm identifier is `AHash-S512`. The prefix is a fixed format
parameter and must not be "corrected" to match.

## Stable format parameters

| Parameter | Value |
| --- | --- |
| Algorithm identifier | `AHash-S512` |
| Version | `1.0.0` |
| Domain prefix | `41486173682D3531320001` |
| Digest | 512 bits |

Changing the prefix, the underlying function or the encoding rule changes digests and requires a new
identifier or version.

## Modules

| Module | Responsibility |
| --- | --- |
| `constants` | Format parameters and limits; the single source of the version |
| `exceptions` | Error hierarchy |
| `utils` | Converts input to a flat byte buffer |
| `core` | `AHash` and `ahash` |
| `file` | Chunked file hashing |
| `batch` | Ordered hashing of many inputs |

## Data flow

A new `AHash` creates a `sha3_512` object primed with `D`. Each `update` converts its argument with
`to_buffer` and feeds it to that object. `bytes` and contiguous buffers are passed without copying.
Strings are encoded to UTF-8, which allocates once. `copy` duplicates the underlying state.

Multi-byte buffers such as `array("I")` are hashed as their raw memory, so digests depend on the
machine's byte order. Serialize to a defined byte order when portability matters.
