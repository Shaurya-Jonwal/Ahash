# Security

AHash-S512 inherits its cryptographic foundation entirely from SHA3-512 (NIST FIPS 202). It adds a
fixed prefix and no other cryptographic operation. It has not been independently audited.

## Domain separation

The prefix makes AHash-S512 digests differ from plain SHA3-512 digests of the same message. This is a
naming convention, not a security barrier: the prefix is public, and anyone can compute `AHash512(M)`
with SHA3-512, or obtain it by hashing `D || M`. Separation holds only if the other protocols you use
do not feed SHA3-512 inputs that begin with `D`.

## Deterministic behavior

The same bytes always give the same digest. An observer can therefore tell when two inputs are equal,
and can confirm a guess about low-entropy input (names, phone numbers, PINs) by hashing candidates.

## Digest length

512 bits, 64 bytes, 128 hex characters. Truncating a digest lowers its strength; this library does
not truncate.

## Collision resistance

FIPS 202 assigns SHA3-512 a design security strength of 256 bits against collisions. This is a design
strength based on public analysis, not a proof. Collisions exist mathematically.

## Preimage resistance

FIPS 202 assigns SHA3-512 a strength of 512 bits against preimage and second-preimage attacks. These
figures assume unpredictable input and do not protect guessable input.

## Input encoding

Strings are encoded as UTF-8 without normalization. Strings that cannot be encoded, such as lone
surrogates, are rejected. Input has no type tag, so `"a"` and `b"a"` give the same digest. Streamed
pieces have no boundaries; use length-prefixed or canonical serialization for structured data.

## File integrity

A digest detects changes only if the expected value comes from a trusted channel. If an attacker can
replace both the file and the published digest, the check proves nothing. Use digital signatures for
authenticity.

## Secrets, passwords and authentication

- Hashing is not encryption and provides no confidentiality.
- AHash must not be used for password storage. It is fast and unsalted. Use Argon2id through a
  dedicated library such as `argon2-cffi`.
- For message authentication use `hmac` with a secret key, not a hand-built keyed hash.
- Compare secret-dependent digests with `hmac.compare_digest`.

## Error messages

Input values are never placed in error messages; only type names, batch indexes and, for files,
paths. The exception object may still hold references to data (for example through `__context__`),
so avoid logging exception internals in sensitive applications.

## Other limitations

Input held in memory is not wiped after hashing. The strength of the implementation depends on the
OpenSSL or built-in code behind your Python's `hashlib`.
