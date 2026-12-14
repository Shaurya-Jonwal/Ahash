from collections.abc import Iterator

import pytest

from ahash import AHashInputError, ahash, hash_many


def test_order_and_types() -> None:
    items = ["Hello", "World", b"Binary Data", bytearray(b"x"), "Hello"]
    assert hash_many(items) == [ahash(item) for item in items]


def test_generator_and_empty() -> None:
    assert hash_many(str(number) for number in range(50)) == [ahash(str(n)) for n in range(50)]
    assert hash_many([]) == []


def test_invalid_item_reports_index() -> None:
    with pytest.raises(AHashInputError, match="index 1") as caught:
        hash_many(["ok", 7, "never"])
    assert isinstance(caught.value.__cause__, AHashInputError)


@pytest.mark.parametrize("single", ["text", b"bytes", bytearray(b"x"), memoryview(b"x")])
def test_single_input_is_rejected(single: object) -> None:
    with pytest.raises(AHashInputError, match="single input"):
        hash_many(single)


@pytest.mark.parametrize("value", [5, None, object()])
def test_non_iterable_is_rejected(value: object) -> None:
    with pytest.raises(AHashInputError, match="iterable"):
        hash_many(value)


def test_iterator_errors_propagate_unchanged() -> None:
    def broken() -> Iterator[str]:
        yield "first"
        raise RuntimeError("source failed")

    with pytest.raises(RuntimeError, match="source failed"):
        hash_many(broken())
