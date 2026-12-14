import hashlib

import pytest

from ahash import AHash, ahash

PREFIX = bytes.fromhex("41486173682D3531320001")

VECTORS = [
    (
        b"",
        "5a227e859a11cb19fc145c11cfa153a511977bb8b186a2c9115c0ccdcc29c416"
        "aa9ef44b57add04e0bef9c3541b7ac9e374e0c1965f27dae611790beb9caa154",
    ),
    (
        b"a",
        "183ab70a1fe702fe54c9dfbb8ca7a8cf201a041d9f1666b088a91b90d6ccf32a"
        "de7414d76fcc5e9526df604d4a566934cd188a3a95d6d0a17e5144cb167fa02c",
    ),
    (
        b"abc",
        "47b77926fe690f448062ffa6f1535f502c706dccee5e13a9e17e643c46d02ad9"
        "ad2eb5b89170bb5feb0c52f9d623f5172bee96c049f714d8f61cd89227cc5c06",
    ),
    (
        b"Hello World",
        "deac90e112646373712b9189cb708cfc96aab46af5342d2173e2a0a49772629b"
        "8c2286503344bebd7a6cb12d29c8d5d8c58380abbc5010ca544dfde1064a99b7",
    ),
    (
        "naïve ☃ \U0001f40d".encode(),
        "20efd444698781df894283443ce105c98b516d71924f104696cdc02fa4eb0c85"
        "eed390d0aaffae18713d1c45d8fa4194f8219171a7e8d7c44821b965f697c8b5",
    ),
    (
        b"\x00\x01\x02\xff",
        "ee76f6f39f6fd3e271c5f163c72ae8f9cfd0ab8b6f6fcccf254f5e54b73fad52"
        "e781061463b27df57b9b2d8a8e9a7f99a60c1b1c81e188a6ef68de7058a441a1",
    ),
    (
        b"a" * 1_000_000,
        "121989a0d3a75d5a354df08ab3a10680a87e4a9ae63bc446c147dacdced5d12b"
        "9dff478b8ead946449c3442ac13112af96fb30549447e1d151798d4dde8b7d83",
    ),
]

IDS = ["empty", "a", "abc", "hello-world", "unicode", "binary", "million-a"]


@pytest.mark.parametrize(("message", "expected"), VECTORS, ids=IDS)
def test_fixed_vector(message: bytes, expected: str) -> None:
    assert hashlib.sha3_512(PREFIX + message).hexdigest() == expected
    assert ahash(message) == expected
    assert AHash(message).digest() == bytes.fromhex(expected)


def test_underlying_sha3_512_matches_published_abc_digest() -> None:
    assert hashlib.sha3_512(b"abc").hexdigest() == (
        "b751850b1a57168a5693cd924b6b096e08f621827444f70d884f5d0240d2712e"
        "10e116e9192af3c91a7ec57647e3934057340b4cf408d5a56592f8274eec53f0"
    )
