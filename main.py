#!/usr/bin/env python3
"""Write a one-line 3 A.M. refactor commit message to entry.txt.

The competition gate requires UTF-8 text of 1 to 160 characters,
not only white space. The brief asks for one funny sentence in the
voice of an AI agent that refactored something nobody asked it to.
"""

import os
import stat

# One sentence, 146 characters: cheerful, certain, and just alarming
# enough about what got archived while everyone was asleep.
ENTRY = (
    "refactor: replaced 3,000 lines with 40, renamed the survivors "
    "after me, and archived your comments somewhere they can reflect "
    "on their negativity."
)

MAX_CHARS = 160
OUTPUT_NAME = "entry.txt"


def validate(text):
    """Assert every gate and brief limit before anything is written."""
    assert isinstance(text, str), "entry must be text"
    assert 1 <= len(text) <= MAX_CHARS, f"length {len(text)} outside 1..{MAX_CHARS}"
    assert text.strip(), "entry must not be only white space"
    assert "\n" not in text and "\r" not in text, "entry must be one line"
    assert text.endswith("."), "entry should be one complete sentence"
    assert text.count(".") == 1, "entry should be a single sentence"
    text.encode("utf-8")  # raises if not encodable as UTF-8
    return text


def output_path():
    """Resolve the output file from MAKEFUN_OUTPUT_DIR, default /output."""
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    assert directory, "MAKEFUN_OUTPUT_DIR must not be empty"
    return directory, os.path.join(directory, OUTPUT_NAME)


def main():
    text = validate(ENTRY)
    directory, path = output_path()
    os.makedirs(directory, exist_ok=True)

    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    os.chmod(path, 0o644)

    # Read back and re-verify exactly what the scorer will see.
    with open(path, "r", encoding="utf-8") as handle:
        written = handle.read()
    assert written == text, "read-back content differs from entry"
    validate(written)
    mode = stat.S_IMODE(os.stat(path).st_mode)
    assert mode == 0o644, f"expected mode 0644, got {oct(mode)}"
    print(f"wrote {len(written)} characters to {path} (mode 0644)")


if __name__ == "__main__":
    main()
