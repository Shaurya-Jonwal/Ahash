import traceback

import pytest

from ahash import (
    AHash,
    AHashConfigurationError,
    AHashError,
    AHashFileError,
    AHashInputError,
    ahash,
)


@pytest.mark.parametrize("value", [1, 1.5, True, [1], {"a": 1}, (1,), {1}, None, object()])
def test_unsupported_types(value: object) -> None:
    with pytest.raises(AHashInputError, match=type(value).__name__):
        ahash(value)


@pytest.mark.parametrize("value", [1, [], {}])
def test_constructor_and_update_reject(value: object) -> None:
    with pytest.raises(AHashInputError):
        AHash(value)
    with pytest.raises(AHashInputError):
        AHash().update(value)


def test_update_rejects_none() -> None:
    with pytest.raises(AHashInputError):
        AHash().update(None)


def test_hierarchy() -> None:
    for error in (AHashInputError, AHashFileError, AHashConfigurationError):
        assert issubclass(error, AHashError)


def test_non_contiguous_buffer() -> None:
    with pytest.raises(AHashInputError, match="contiguous"):
        ahash(memoryview(b"abcdef")[::2])


def test_released_buffer() -> None:
    view = memoryview(b"abc")
    view.release()
    with pytest.raises(AHashInputError):
        ahash(view)


@pytest.mark.parametrize("value", ["hunter2\ud800", ["hunter2"], {"password": "hunter2"}])
def test_messages_do_not_leak_input(value: object) -> None:
    with pytest.raises(AHashInputError) as caught:
        ahash(value)
    report = "".join(traceback.format_exception(caught.value))
    message = str(caught.value)
    assert "hunter2" not in message
    assert "ud800" not in report
