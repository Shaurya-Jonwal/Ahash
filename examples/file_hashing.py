import sys
import tempfile
from pathlib import Path

from ahash import AHashFileError, hash_file


def main(paths: list[str]) -> int:
    status = 0
    for path in paths:
        try:
            print(f"{hash_file(path)}  {path}")
        except AHashFileError as error:
            print(error, file=sys.stderr)
            status = 1
    return status


if __name__ == "__main__":
    if sys.argv[1:]:
        sys.exit(main(sys.argv[1:]))
    with tempfile.TemporaryDirectory() as directory:
        sample = Path(directory) / "example.bin"
        sample.write_bytes(bytes(4 * 1024 * 1024))
        sys.exit(main([str(sample)]))
