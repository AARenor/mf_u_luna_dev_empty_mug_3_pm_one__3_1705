import os
import sys
from pathlib import Path

TEXT = (
    "My coffee ring dried into a resignation letter. It’s 3 PM. I’m the mug "
    "sitting on it. Refill me before I clear out my desk."
)


def output_dir() -> Path:
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR") or "/output")


def main() -> None:
    text = TEXT
    assert 1 <= len(text) <= 280
    directory = output_dir()
    directory.mkdir(parents=True, exist_ok=True)
    (directory / "entry.txt").write_bytes(text.encode("utf-8"))
    print(len(text), file=sys.stderr)


if __name__ == "__main__":
    main()
