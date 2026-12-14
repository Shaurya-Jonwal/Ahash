from typing import Any

from ahash import AHashInputError, hash_many

items: list[str | bytes] = ["Hello", "World", b"Binary Data"]
for item, digest in zip(items, hash_many(items), strict=True):
    print(f"{item!r}: {digest[:32]}...")

invalid: list[Any] = ["valid", 42]
try:
    hash_many(invalid)
except AHashInputError as error:
    print(error)
