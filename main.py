#!/usr/bin/env python3
"""Marta Is Still in the Rain — one-line phone-at-3% entry.

Writes one plain-text line (127 chars, limit 140) from the phone's
point of view to entry.txt via four fallback paths. Stdlib only,
deterministic, exits 0 even if a target path is unwritable.
"""

import os
import sys

ENTRY = (
    "I'm at 3%, Marta's locked out in the rain, her spare-key code "
    "is in your notes, and you just scrolled past it twice for a meme."
)


def target_paths():
    paths = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        paths.append(os.path.join(env_dir, "entry.txt"))
    paths.append("/output/entry.txt")
    paths.append(os.path.join("output", "entry.txt"))
    paths.append("entry.txt")
    return paths


def main():
    text = ENTRY.strip()
    assert 1 <= len(text) <= 140, len(text)
    assert "\n" not in text
    assert "http" not in text and "#" not in text
    for path in target_paths():
        try:
            parent = os.path.dirname(path)
            if parent:
                os.makedirs(parent, exist_ok=True)
            with open(path, "w", encoding="utf-8", newline="\n") as fh:
                fh.write(text + "\n")
        except OSError:
            continue
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
