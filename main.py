"""Funniest Error Message for Real Life Wins - make.fun entry.

Writes one single-sentence error message to entry.txt in the output
directory the grader provides (MAKEFUN_OUTPUT_DIR, else /output).
"""

import os
import sys

ENTRY = (
    "Error 422 Unprocessable Entity: the three-year-old demanded "
    "triangle toast, got perfect triangles, and rejected them for "
    "being triangles."
)


def output_dir():
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def validate(text):
    """Mirror the sealed gate and the brief before anything is written."""
    if not 1 <= len(text) <= 180:
        raise ValueError("entry must be 1 to 180 characters")
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if len(text.split()) > 25:
        raise ValueError("entry must be at most 25 words")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be a single sentence")
    if "Error 422" not in text:
        raise ValueError("entry must carry its realistic error code")
    return text


def main():
    validate(ENTRY)
    target_dir = output_dir()
    os.makedirs(target_dir, exist_ok=True)
    path = os.path.join(target_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
