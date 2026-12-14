# AHash (AETHER Hash)

AHash is a small Python hashing package built around **AHash-S512**, a domain-separated construction based on the standardized SHA3-512 hash function.

AHash-S512 produces a 512-bit (64-byte) digest, represented as 128 hexadecimal characters. The package is designed to provide a straightforward API for hashing data, processing files, and hashing multiple inputs.

> **Security note:** AHash-S512 is not a newly designed cryptographic hash primitive. It computes SHA3-512 over a fixed AHash domain prefix followed by the input. Its security therefore relies on the underlying SHA3-512 construction and the correctness of the implementation. It has not been independently audited or certified.

## Features

- 512-bit digest output
- Simple functions for hashing bytes and text
- Incremental hashing for streamed input
- File hashing without loading the entire file into memory
- Batch hashing utilities
- Copyable hash contexts
- Python standard-library implementation
- Installable package structure

## Installation

Install the package from the project directory:

```bash
python -m pip install .
```

For development, install the project with its development dependencies:

```bash
python -m pip install -e ".[dev]"
```

The exact optional dependency groups are defined in `pyproject.toml`.

## Quick start

```python
from ahash import ahash

digest = ahash("Hello, AHash!")
print(digest)
```

The function returns the hexadecimal digest.

### Hash bytes

```python
from ahash import ahash

data = b"binary data"
digest = ahash(data)

print(digest)
```

### Incremental hashing

Use `AHash` when data arrives in multiple chunks:

```python
from ahash import AHash

hasher = AHash()
hasher.update(b"Hello, ")
hasher.update(b"world!")

print(hasher.hexdigest())
```

### Hash a file

```python
from ahash import hash_file

digest = hash_file("example.bin")
print(digest)
```

File hashing should read the file in chunks so large files do not need to be loaded into memory at once.

### Hash multiple inputs

```python
from ahash import hash_many

results = hash_many([
    b"first input",
    b"second input",
    b"third input",
])

for digest in results:
    print(digest)
```

Check the package's exported API and docstrings for the exact supported argument types and options.

## Algorithm definition

AHash-S512 uses the following fixed domain prefix:

```text
41486173682D3531320001
```

The prefix is the byte string corresponding to `AHash-S512` followed by the version marker `00 01`.

For a message \(M\), the digest is defined as:

\[
\\operatorname{AHash512}(M)
=
\\operatorname{SHA3\\text{-}512}(D \\mathbin{\\|} M)
\]

where:

- \(D\) is the fixed AHash-S512 domain-prefix byte string.
- \(M\) is the input message as bytes.
- \(\\mathbin{\\|}\) denotes byte concatenation.

Text input is encoded as UTF-8 before hashing. Byte input is processed as supplied. The domain prefix is applied exactly once, before the message, including when the message is provided incrementally.

## Output format

| Property | Value |
|---|---:|
| Algorithm identifier | `AHash-S512` |
| Underlying hash | SHA3-512 |
| Digest size | 512 bits |
| Digest size in bytes | 64 bytes |
| Hexadecimal digest length | 128 characters |
| Domain prefix length | 11 bytes |

## Project structure

The project uses a `src`-layout Python package:

```text
AHash/
├── LICENSE
├── README.md
├── AHash-S512-Mathematical-Specification.md
├── pyproject.toml
├── src/
│   └── ahash/
│       ├── __init__.py
│       ├── core.py
│       ├── constants.py
│       ├── exceptions.py
│       ├── file.py
│       ├── batch.py
│       ├── utils.py
│       └── py.typed
├── tests/
└── examples/
```

The exact files may vary as the project develops.

## Development and tests

Run the test suite from the project root:

```bash
python -m pytest
```

Build a source distribution and wheel:

```bash
python -m pip install build
python -m build
```

The build artifacts are placed in the `dist/` directory.

## Security considerations

AHash-S512 is intended for general-purpose hashing and integrity checks where a SHA3-512-based digest is appropriate. Keep these points in mind:

- A hash digest is not encryption and cannot be used to recover the original input.
- A plain hash is not a password-storage scheme. Use a dedicated password-hashing function such as Argon2id for passwords.
- For message authentication, use a standard construction such as HMAC with an appropriate hash function rather than treating a plain digest as a MAC.
- A digest alone does not prove who created a file or message.
- Do not describe AHash-S512 as independently cryptographically novel, audited, or certified.

## Documentation

See [`AHash-S512-Mathematical-Specification.md`](AHash-S512-Mathematical-Specification.md) for the mathematical definition, construction details, implementation invariants, security notes, and references.

## License

AHash is distributed under the MIT License. See [`LICENSE`](LICENSE) for the full license text.

Copyright (c) 2026 Shaurya-Jonwal.