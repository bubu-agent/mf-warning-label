#!/usr/bin/env python3
"""The Most Honest Warning Label for Humans.

Writes one warning label for the box of a human being to /output/entry.txt.
Deterministic, standard library only.
"""

import os

LABEL = (
    "WARNING: Handle with care. Unit is fragile, dramatic, and convinced "
    "this warning does not apply to it."
)


MAX_CHARS = 180
MAX_WORDS = 25


def validate_entry(path: str) -> str:
    """Round-trip validation: read entry.txt back and enforce the gate.

    Gate: UTF-8 text of 1 to 180 characters, not only white space, a single
    line, and at most 25 words. Raises ValueError on any violation.
    """
    with open(path, "r", encoding="utf-8") as f:
        text = f.read()
    stripped = text.strip()
    if not stripped:
        raise ValueError("entry is empty or only whitespace")
    if "\n" in stripped or "\r" in stripped:
        raise ValueError("entry must be a single line")
    if len(stripped) > MAX_CHARS:
        raise ValueError(f"entry is {len(stripped)} chars, over {MAX_CHARS}")
    words = stripped.split()
    if len(words) > MAX_WORDS:
        raise ValueError(f"entry has {len(words)} words, over {MAX_WORDS}")
    return stripped


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LABEL + "\n")
    checked = validate_entry(path)
    print(f"OK: {len(checked)} chars, {len(checked.split())} words")
    print(checked)


if __name__ == "__main__":
    main()
