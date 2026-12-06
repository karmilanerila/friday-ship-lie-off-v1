#!/usr/bin/env python3
"""Friday Ship Lie-Off entry.

Writes one line (140 characters or fewer) to entry.txt in the
output directory. The line is the most convincing lie a developer
tells themselves right before shipping on a Friday: the rollback
is two minutes, except the two minutes have already been spent
explaining it for three hours.
"""

import os

ENTRY = (
    "It's fine, the rollback takes two minutes - two minutes I've "
    "now spent explaining to Dave for three hours."
)

MAX_CHARS = 140


def validate(text):
    """Gate check, mirroring the competition gate: 1-140 chars, UTF-8,
    not only whitespace."""
    stripped = text.strip()
    if not stripped:
        raise ValueError("entry is only whitespace")
    if len(stripped) > MAX_CHARS:
        raise ValueError("entry must be 1-140 characters, got %d" % len(stripped))
    stripped.encode("utf-8")
    return stripped


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    text = validate(ENTRY)
    with open(path, "wb") as handle:
        handle.write(text.encode("utf-8"))
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
