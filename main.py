#!/usr/bin/env python3
"""Copy the bundled one-line review to the grader output directory.

Standard library only. The repository may be mounted read-only and the
working directory may be /, so every path is resolved from this file's
own location or from MAKEFUN_OUTPUT_DIR -- never from the cwd.
"""

import os
import shutil
import sys

MAX_CHARS = 180
MAX_WORDS = 25


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.txt")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    dest = os.path.join(out_dir, "entry.txt")

    with open(source, "rb") as fh:
        payload = fh.read()

    text = payload.decode("utf-8")
    stripped = text.strip()
    if not stripped:
        print("entry.txt is empty", file=sys.stderr)
        return 1
    if not 1 <= len(text) <= MAX_CHARS:
        print(f"entry.txt is {len(text)} chars, limit is {MAX_CHARS}", file=sys.stderr)
        return 1
    words = stripped.split()
    if len(words) > MAX_WORDS:
        print(f"entry.txt is {len(words)} words, limit is {MAX_WORDS}", file=sys.stderr)
        return 1
    # The brief is one sentence closing with a star rating: keep the
    # bundled text to a single line that ends in filled/empty stars.
    if "\n" in stripped or "\r" in stripped:
        print("entry.txt must be a single line", file=sys.stderr)
        return 1
    if not stripped.endswith(("★", "☆")):
        print("entry.txt must close with a star rating", file=sys.stderr)
        return 1

    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(source, dest)
    os.chmod(dest, 0o644)

    with open(dest, "rb") as fh:
        written = fh.read()
    if written != payload:
        print("output bytes differ from bundled entry.txt", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
