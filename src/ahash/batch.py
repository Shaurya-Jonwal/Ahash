from __future__ import annotations

from collections.abc import Iterable
from typing import cast

from .core import ahash
from .exceptions import AHashInputError
from .utils import HashInput


def _is_single_input(value: object) -> bool:
    if isinstance(value, str):
        return True
    try:
        memoryview(cast("bytes", value))
    except TypeError:
        return False
    except (BufferError, ValueError):
        pass
    return True


def hash_many(items: Iterable[HashInput]) -> list[str]:
    """Hash every item and return the hex digests in input order.

    Items are consumed one at a time, but all digests are held in the returned list.
    """
    if _is_single_input(items):
        raise AHashInputError("hash_many expects an iterable of inputs, not a single input")
    try:
        iterator = iter(items)
    except TypeError as error:
        raise AHashInputError(f"items must be iterable, not {type(items).__name__}") from error

    results: list[str] = []
    for index, item in enumerate(iterator):
        try:
            results.append(ahash(item))
        except AHashInputError as error:
            raise AHashInputError(f"item at index {index}: {error}") from error
    return results
