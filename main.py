#!/usr/bin/env python3
"""Just One More Dependency - v2 one-liner entry.

Writes a single funny line to entry.txt in the output directory.
Stdlib only.
"""

import os
from pathlib import Path

LINE = (
    "I need license-lawyer: my 412 packages carry 37 licenses, "
    "one bans Tuesdays, and license-lawyer just billed itself "
    "as dependency number 413."
)


def output_dir() -> Path:
    """Resolve output dir: MAKEFUN_OUTPUT_DIR, then OUT_DIR, then /output."""
    for name in ("MAKEFUN_OUTPUT_DIR", "OUT_DIR"):
        value = os.environ.get(name)
        if value:
            return Path(value)
    return Path("/output")


def validate(line: str) -> str:
    """Gate: 1-200 UTF-8 characters, not only whitespace, exactly one line."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    if not 1 <= len(line) <= 200:
        raise ValueError(f"entry length {len(line)} outside 1-200 characters")
    # Round-trip through UTF-8 to prove it encodes cleanly.
    line.encode("utf-8").decode("utf-8")
    return line


def main() -> None:
    line = validate(LINE)
    out = output_dir()
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(line, encoding="utf-8")


if __name__ == "__main__":
    main()
