# AHash-S512: Mathematical Specification and Bibliography

**Project:** AETHER Hash (AHash)\
**Specification:** AHash-S512\
**Version:** 1.0.0-draft\
**Digest size:** 512 bits (64 bytes)\
**Status:** Proposed domain-separated construction based on SHA3-512

------------------------------------------------------------------------

## 1. Scope and security status

AHash-S512 is defined as a domain-separated SHA3-512 construction. It
provides a distinct algorithm identifier and input domain while relying
on the standardized SHA3-512 function for its cryptographic foundation.

It is **not** an independently designed hash permutation or a newly
validated cryptographic primitive. Its security properties are inherited
from the underlying SHA3-512 construction, subject to correct
implementation and use.

The construction is intended for general-purpose hashing and
data-integrity identifiers. It is not a password-hashing function.
Password storage should use a dedicated password-hashing scheme such as
Argon2id.

## 2. Notation

  ------------------------------------------------------------------------------
  Symbol                                     Meaning
  ------------------------------------------ -----------------------------------
  \(M\)                                      Original message, represented as
                                             bytes

  \(D\)                                      AHash domain-separation prefix

  (`\parallel`{=tex})                        Byte-string concatenation

  \(H\)                                      Resulting digest

  (`\operatorname{SHA3\text{-}512}`{=tex})   Standardized SHA3-512 hash function

  \(b\)                                      Internal sponge state width, in
                                             bits

  \(r\)                                      Sponge rate, in bits

  \(c\)                                      Sponge capacity, in bits

  \(d\)                                      Digest length, in bits
  ------------------------------------------------------------------------------

For a string input, AHash first encodes the string as UTF-8. For a
bytes-like input, the byte sequence is used directly.

## 3. AHash-S512 domain separation

The fixed domain prefix is:

``` text
41 48 61 73 68 2D 35 31 32 00 01
```

As a continuous hexadecimal string:

``` text
41486173682D3531320001
```

The corresponding byte sequence begins with the ASCII text `AHash-512`,
followed by two version/domain bytes.

Define the AHash message (M') as:

\[ M' = D `\parallel `{=tex}M \]

The AHash-S512 digest is:

\[ `\boxed{
\operatorname{AHash512}(M)
=
\operatorname{SHA3\text{-}512}(D \parallel M)
}`{=tex} \]

The domain prefix distinguishes AHash-S512 inputs from ordinary,
unprefixed SHA3-512 inputs. The prefix is a public format constant, not
a secret key.

## 4. Digest dimensions

SHA3-512 produces a 512-bit digest:

\[ d = 512 `\text{ bits}`{=tex} \]

Converting bits to bytes:

\[ `\text{digest bytes}`{=tex} = `\frac{512}{8}`{=tex} = 64 \]

Each hexadecimal character represents four bits:

\[ `\text{hexadecimal characters}`{=tex} = `\frac{512}{4}`{=tex} = 128
\]

Therefore, every AHash-S512 result has:

-   512 bits;
-   64 bytes in binary form;
-   128 lowercase hexadecimal characters in hexadecimal form.

## 5. SHA-3 sponge construction

SHA3-512 is based on the Keccak sponge construction. The sponge state
width is:

\[ b = 1600 `\text{ bits}`{=tex} \]

The state is divided into a rate (r) and capacity (c):

\[ b = r + c \]

For SHA3-512:

\[ r = 576 `\text{ bits}`{=tex} \]

\[ c = 1024 `\text{ bits}`{=tex} \]

Thus:

\[ 1600 = 576 + 1024 \]

The state can be represented as a 5-by-5 array of 64-bit lanes:

\[ A\[x,y\], `\qquad 0`{=tex} `\leq `{=tex}x,y \< 5 \]

The total number of bits is:

\[ 5 `\times 5`{=tex} `\times 64`{=tex} = 1600 \]

The Keccak-f\[1600\] permutation uses 24 rounds.

## 6. Sponge processing model

At a high level, a sponge construction has two phases:

1.  **Absorbing:** padded input blocks are combined with the rate
    portion of the state, with the permutation applied between blocks.
2.  **Squeezing:** output bits are read from the rate portion of the
    state, applying the permutation again if more output is required.

A simplified abstract representation is:

\[ S_0 = 0\^b \]

For each padded input block (P_i):

\[ S\_{i+1} = f`\left`{=tex}(S_i `\oplus `{=tex}(P_i
`\parallel 0`{=tex}\^c)`\right`{=tex}) \]

Here, (f) is the Keccak-f permutation and the block is placed in the
rate portion of the state. This equation is an abstract sponge
description; the exact bit ordering, padding, and lane mapping are
specified by the SHA-3 standard.

For SHA3-512, the standard SHA-3 domain-separation and padding rules are
part of the standardized SHA3-512 function. AHash does not implement a
second padding scheme around the SHA3 function. It prefixes the message
and delegates the complete SHA3-512 operation to the standard
implementation.

The 512-bit digest is extracted according to the SHA3-512 specification.

## 7. Keccak-f\[1600\] permutation notation

The Keccak state is commonly represented as 25 lanes:

\[ A\[x,y\] `\in `{=tex}{0,1}\^{64} \]

The Keccak-f\[1600\] permutation is composed of 24 rounds. Each round
contains five steps:

\[
`\theta`{=tex}, `\rho`{=tex}, `\pi`{=tex}, `\chi`{=tex}, `\iota`{=tex}
\]

These steps are defined by the Keccak specification. AHash-S512 does not
replace or modify them.

### 7.1 Theta

Column parity is computed as:

\[ C\[x\] = `\bigoplus`{=tex}\_{y=0}\^{4} A\[x,y\] \]

Then:

\[ D\[x\] = C\[x-1\]
`\oplus `{=tex}`\operatorname{ROT}`{=tex}(C\[x+1\],1) \]

Indices are taken modulo 5. Each lane is updated:

\[ A\[x,y\] `\leftarrow `{=tex}A\[x,y\] `\oplus `{=tex}D\[x\] \]

### 7.2 Rho

Each lane is rotated by a lane-specific offset:

\[ A\[x,y\]
`\leftarrow `{=tex}`\operatorname{ROT}`{=tex}(A\[x,y\],r\[x,y\]) \]

The offsets (r\[x,y\]) are fixed by the Keccak specification.

### 7.3 Pi

The lanes are permuted according to the fixed Keccak coordinate mapping:

\[ B\[y,(2x+3y)`\bmod 5`{=tex}\] = A\[x,y\] \]

### 7.4 Chi

A nonlinear transformation is applied independently to each row:

\[ A\[x,y\] = B\[x,y\] `\oplus`{=tex} `\left`{=tex}(
`\neg `{=tex}B\[x+1,y\] `\land `{=tex}B\[x+2,y\] `\right`{=tex}) \]

The lane indices are modulo 5. Operations are performed on 64-bit lanes.

### 7.5 Iota

A round constant is XORed into the first lane:

\[ A\[0,0\] `\leftarrow `{=tex}A\[0,0\] `\oplus `{=tex}RC_i \]

where (RC_i) is the round constant for round (i).

The exact round constants, rotation offsets, bit ordering, padding, and
encoding rules must follow the normative SHA-3/Keccak specifications
cited in the bibliography. They should not be independently improvised.

## 8. Python reference definition

The core construction can be expressed using Python's standard library:

``` python
import hashlib

DOMAIN_PREFIX = bytes.fromhex(
    "41486173682D3531320001"
)

def ahash(data):
    if isinstance(data, str):
        data = data.encode("utf-8")
    elif isinstance(data, (bytes, bytearray, memoryview)):
        data = bytes(data)
    else:
        raise TypeError("Input must be str or bytes-like")

    return hashlib.sha3_512(
        DOMAIN_PREFIX + data
    ).hexdigest()
```

The equivalent mathematical definition is:

\[ `\operatorname{ahash}`{=tex}(M) =
`\operatorname{hex}`{=tex}`\left`{=tex}(
`\operatorname{SHA3\text{-}512}`{=tex}(D `\parallel `{=tex}M)
`\right`{=tex}) \]

where `hex` encodes the 64-byte digest as 128 lowercase hexadecimal
characters.

For streaming input, the implementation initializes a SHA3-512 context,
updates it once with (D), and then updates it with each input chunk in
order. This is equivalent to hashing the concatenated byte sequence (D
`\parallel `{=tex}M).

## 9. Required implementation invariants

A conforming AHash-S512 implementation must satisfy:

1.  The domain prefix is exactly the 11-byte sequence specified in
    Section 3.
2.  String inputs are encoded using UTF-8.
3.  Bytes-like inputs are interpreted without text decoding.
4.  The domain prefix is processed exactly once at the beginning of each
    new hash context.
5.  Input chunks are processed in their original order.
6.  The binary digest is exactly 64 bytes.
7.  The hexadecimal digest is exactly 128 lowercase characters.
8.  Calling `digest()` or `hexdigest()` must not destroy the state if
    the public API promises repeatable, non-finalizing digest access.
9.  A copied context must evolve independently from its source.
10. The implementation must not silently substitute SHA-512, SHA-3
    variants, or another hash algorithm.

## 10. Security considerations

### 10.1 Collision resistance

A collision is a pair of distinct messages (M_1) and (M_2) for which:

\[ M_1 `\ne `{=tex}M_2 \]

but:

\[ H(M_1) = H(M_2) \]

For an ideal 512-bit hash, the generic birthday-bound work factor for
finding a collision is approximately:

\[ 2\^{512/2} = 2\^{256} \]

This is an idealized generic bound, not a guarantee that every
construction with a 512-bit output achieves 256-bit collision security.
Actual security depends on the underlying construction and
cryptanalysis.

### 10.2 Preimage resistance

Given a digest (h), a preimage problem is to find a message (M) such
that:

\[ H(M) = h \]

For an ideal 512-bit hash, generic exhaustive search is approximately:

\[ 2\^{512} \]

This is a generic idealized estimate, not a proof of the security of a
particular implementation.

### 10.3 Domain separation

The domain prefix is public. Its purpose is to separate the AHash-S512
input domain from other uses of SHA3-512.

It does not encrypt input, authenticate a sender, or act as a secret
key.

### 10.4 Password storage

AHash-S512 is not designed for password storage. Passwords should be
processed with a dedicated, configurable password-hashing algorithm such
as Argon2id, using an appropriate salt and parameters.

### 10.5 Authentication

A plain hash does not authenticate the origin of a message. When keyed
message authentication is needed, use a standardized MAC such as HMAC
with an appropriate hash function.

### 10.6 Experimental variants

Any future independently designed AHash permutation must be treated as
experimental until it has a complete specification, test vectors,
implementation review, and independent cryptanalysis. Statistical tests
alone do not establish cryptographic security.

## 11. Test-vector definition

A test vector consists of:

-   the original message bytes (M);
-   the fixed prefix (D);
-   the expected digest computed independently as SHA3-512 over (D
    `\parallel `{=tex}M).

The reference calculation is:

``` python
import hashlib

message = b"Hello World"
domain = bytes.fromhex("41486173682D3531320001")

expected = hashlib.sha3_512(
    domain + message
).hexdigest()

print(expected)
```

Implementations should store fixed expected outputs generated
independently of the AHash code under test. Tests should cover empty
input, ASCII, Unicode, binary input, incremental updates, and large
inputs.

## 12. Bibliography

The following sources define or document the cryptographic and software
foundations used by AHash-S512.

1.  **National Institute of Standards and Technology (NIST).** *FIPS PUB
    202: SHA-3 Standard: Permutation-Based Hash and Extendable-Output
    Functions.* August 2015.\
    DOI: https://doi.org/10.6028/NIST.FIPS.202\
    Primary normative reference for SHA3-512, the Keccak-p/Keccak-f
    permutation family, and SHA-3 domain and padding behavior.

2.  **National Institute of Standards and Technology (NIST).** *FIPS PUB
    180-4: Secure Hash Standard (SHS).* August 2015.\
    DOI: https://doi.org/10.6028/NIST.FIPS.180-4\
    Background and reference for standardized hash functions including
    SHA-512. SHA-512 is not the primitive used by AHash-S512.

3.  **Bertoni, G., Daemen, J., Peeters, M., and Van Assche, G.** *The
    Keccak SHA-3 Submission.* 2011.\
    https://keccak.team/files/Keccak-submission-3.pdf\
    Technical description of the Keccak family and its permutation-based
    sponge construction.

4.  **Bertoni, G., Daemen, J., Peeters, M., and Van Assche, G.** *The
    Keccak Reference.* Keccak Team.\
    https://keccak.team/keccak_specs_summary.html\
    Reference material for Keccak state structure, permutation steps,
    and implementation parameters.

5.  **Python Software Foundation.** *hashlib --- Secure hashes and
    message digests.* Python documentation.\
    https://docs.python.org/3/library/hashlib.html\
    Documentation for Python's standard-library hashing interface,
    including `sha3_512`, incremental updates, digest retrieval, and
    context copying.

6.  **National Institute of Standards and Technology (NIST).** *NIST SP
    800-107 Rev. 1: Recommendation for Applications Using Approved Hash
    Algorithms.* August 2012.\
    DOI: https://doi.org/10.6028/NIST.SP.800-107r1\
    Guidance on applications and security considerations for approved
    hash algorithms.

7.  **Biryukov, A., Dinu, D., Khovratovich, D., and Josefsson, S.**
    *Argon2 Memory-Hard Function for Password Hashing and Proof-of-Work
    Applications.* RFC 9106, September 2021.\
    https://www.rfc-editor.org/rfc/rfc9106\
    Reference for Argon2, recommended when password hashing rather than
    general-purpose hashing is required.

8.  **Krawczyk, H., Bellare, M., and Canetti, R.** *HMAC: Keyed-Hashing
    for Message Authentication.* RFC 2104, February 1997.\
    https://www.rfc-editor.org/rfc/rfc2104\
    Reference for keyed message authentication using hash functions.

------------------------------------------------------------------------

## 13. Specification summary

The AHash-S512 construction is:

\[ `\boxed{
\operatorname{AHash512}(M)
=
\operatorname{SHA3\text{-}512}
\left(
\texttt{41486173682D3531320001}
\parallel M
\right)
}`{=tex} \]

  Parameter            Value
  -------------------- ---------------------------
  Construction         Domain-separated SHA3-512
  Domain prefix        `41486173682D3531320001`
  State width          1600 bits
  Rate                 576 bits
  Capacity             1024 bits
  Permutation          Keccak-f\[1600\]
  Permutation rounds   24
  Digest               512 bits
  Binary output        64 bytes
  Hex output           128 characters
  String encoding      UTF-8
  Version              1.0.0-draft

**Status:** This document specifies the proposed AHash-S512 version 1.0
construction. It does not certify an implementation, establish
independent cryptographic security, or claim that AHash is a newly
designed SHA-3 replacement.

---


## Project authorship

- **Author / copyright holder:** Shaurya-Jonwal
- **GitHub profile:** https://github.com/Shaurya-Jonwal
- **Project:** AHash (AETHER Hash)
- **License:** MIT
- **Copyright:** © 2026 Shaurya-Jonwal

## License

AHash-S512 is distributed under the MIT License. The complete license text is provided in the separate `LICENSE` file at the project root.

The MIT License permits use, copying, modification, merging, publication, distribution, sublicensing, and sale, subject to preservation of the copyright and license notice. It is provided without warranty or liability. See the `LICENSE` file for the complete legal text.

