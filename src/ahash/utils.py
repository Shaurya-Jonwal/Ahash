from __future__ import annotations

from pickle import PickleBuffer
from typing import TYPE_CHECKING, Union, cast

from .exceptions import AHashInputError

if TYPE_CHECKING:
    from array import array
    from mmap import mmap

HashInput = Union[str, bytes, bytearray, memoryview, "array[int]", "array[float]", "mmap"]


def to_buffer(data: object) -> bytes | memoryview:
    if isinstance(data, str):
        try:
            return data.encode("utf-8")
        except UnicodeEncodeError:
            raise AHashInputError("string input cannot be encoded as UTF-8") from None
    if isinstance(data, bytes):
        return data
    try:
        view = memoryview(cast("bytes", data))
        contiguous = view.c_contiguous
        flat = PickleBuffer(view).raw() if contiguous else None
    except TypeError as error:
        raise AHashInputError(
            f"expected str or a bytes-like object, not {type(data).__name__}"
        ) from error
    except (BufferError, ValueError) as error:
        raise AHashInputError("input buffer is not accessible") from error
    if flat is None:
        raise AHashInputError("input buffer must be C-contiguous")
    return flat
