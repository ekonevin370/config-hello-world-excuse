#!/usr/bin/env python3
"""Print a one-line excuse for over-engineering Hello World."""

import os
from pathlib import Path

ENTRY = (
    "I added a 400-line config file to print hello world because "
    "hello ships behind a feature flag and world is still in staged rollout."
)


def validate(entry: str) -> None:
    """Enforce the contest gate and the brief's required ingredients."""
    assert entry.strip() == entry, "entry must not have surrounding whitespace"
    assert "\n" not in entry and "\r" not in entry, "entry must be one line"
    assert 1 <= len(entry.encode("utf-8")) <= 300, "entry must be 1-300 UTF-8 chars"
    lowered = entry.lower()
    for required in ("400-line config file", "hello world"):
        assert required in lowered, f"entry must mention {required!r}"


def main() -> None:
    validate(ENTRY)

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
