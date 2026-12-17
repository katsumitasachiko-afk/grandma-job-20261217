#!/usr/bin/env python3
"""Write the deterministic Make Fun entry and report its gate metrics."""

from __future__ import annotations

import hashlib
import os
from pathlib import Path

ENTRY = (
    "I test websites for older eyes like a shopper; after 20 buttons fail, "
    "I confess I am the annoying old lady who fixes them."
)

MAX_GATE_WORDS = 25
TARGET_MIN_WORDS = 19
TARGET_MAX_WORDS = 24
TARGET_MIN_CHARS = 110
TARGET_MAX_CHARS = 155


def validate_entry(entry: str) -> tuple[int, int]:
    """Check the binding sentence gate and the requested target bands."""
    word_count = len(entry.split())
    char_count = len(entry)
    terminal_marks = sum(mark in ".?!" for mark in entry)

    assert word_count <= MAX_GATE_WORDS, (
        f"entry has {word_count} words; gate allows {MAX_GATE_WORDS}"
    )
    assert TARGET_MIN_WORDS <= word_count <= TARGET_MAX_WORDS, (
        f"entry has {word_count} words; target is "
        f"{TARGET_MIN_WORDS}-{TARGET_MAX_WORDS}"
    )
    assert TARGET_MIN_CHARS <= char_count <= TARGET_MAX_CHARS, (
        f"entry has {char_count} characters; target is "
        f"{TARGET_MIN_CHARS}-{TARGET_MAX_CHARS}"
    )
    assert terminal_marks == 1 and entry.endswith("."), (
        "entry must contain exactly one finished sentence"
    )

    return word_count, char_count


def main() -> None:
    word_count, char_count = validate_entry(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"

    output_path.write_bytes(ENTRY.encode("utf-8"))
    digest = hashlib.sha256(output_path.read_bytes()).hexdigest()

    print(f"chars={char_count} words={word_count} sha256={digest}")


if __name__ == "__main__":
    main()
