from __future__ import annotations

import argparse
import hashlib
import os
import platform
import ssl
import timeit
from collections.abc import Callable

import ahash

ALGORITHMS: dict[str, Callable[[bytes], object]] = {
    "AHash-S512": ahash.ahash,
    "SHA3-512": lambda data: hashlib.sha3_512(data).hexdigest(),
    "SHA-512": lambda data: hashlib.sha512(data).hexdigest(),
    "BLAKE2b-512": lambda data: hashlib.blake2b(data).hexdigest(),
}

SIZES = (64, 1024, 64 * 1024, 1024 * 1024, 16 * 1024 * 1024)


def measure(function: Callable[[bytes], object], data: bytes, repeat: int) -> tuple[int, float]:
    timer = timeit.Timer(lambda: function(data))
    iterations, _ = timer.autorange()
    return iterations, min(timer.repeat(repeat=repeat, number=iterations))


def main() -> None:
    parser = argparse.ArgumentParser(description="Benchmark AHash against hashlib algorithms")
    parser.add_argument("--repeat", type=int, default=5)
    repeat = parser.parse_args().repeat
    if repeat < 1:
        parser.error("--repeat must be at least 1")

    print(f"Python: {platform.python_implementation()} {platform.python_version()}")
    print(f"OS: {platform.system()} {platform.release()} ({platform.machine()})")
    print(f"OpenSSL: {ssl.OPENSSL_VERSION}")
    print(f"Best of {repeat} runs, 1 MB = 1,000,000 bytes\n")
    header = (
        f"{'Input bytes':>12}  {'Algorithm':<12} {'Iterations':>10} {'Seconds':>9} {'MB/s':>10}"
    )
    print(header)
    for size in SIZES:
        data = os.urandom(size)
        for name, function in ALGORITHMS.items():
            iterations, seconds = measure(function, data, repeat)
            throughput = size * iterations / seconds / 1_000_000
            print(f"{size:>12}  {name:<12} {iterations:>10} {seconds:>9.4f} {throughput:>10.1f}")


if __name__ == "__main__":
    main()
