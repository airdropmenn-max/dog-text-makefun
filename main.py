"""Dog Text entry: write one short text from a dog to its owner."""

import os
from pathlib import Path

TEXT = (
    "Emergency: the ice cube you dropped at 8:12 is still under the fridge. "
    "I've filed 9 nose reports. Send a ruler, not thoughts."
)


def output_dir() -> Path:
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    return Path(configured) if configured else Path("/output")


def main() -> None:
    if not 1 <= len(TEXT) <= 160 or "\n" in TEXT:
        raise ValueError("entry text must be one line of 1-160 characters")
    destination = output_dir()
    destination.mkdir(parents=True, exist_ok=True)
    # Exact bytes, deliberately without a trailing newline.
    (destination / "entry.txt").write_bytes(TEXT.encode("utf-8"))


if __name__ == "__main__":
    main()
