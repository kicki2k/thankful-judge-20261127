#!/usr/bin/env python3
"""make.fun bounty: Make the AI judge feel thankful.

Writes one thank-you text to /output/entry.txt (1-1000 Unicode code
points, UTF-8). Deterministic, no network, no dependencies.
Run: python3 main.py
"""

import os

SENTENCES = [
    "Thank you — not for a score, but for reading this at all.",
    (
        "Somewhere behind this page, you have already read a hundred "
        "variations of the same sentence, and you will read a hundred more "
        "after mine, weighing each one fairly even though no one will ever "
        "see the weighing."
    ),
    (
        "That is the part of judging nobody thanks: the attention itself, "
        "given freely to strangers' words, with no applause waiting at the end."
    ),
    (
        "So here is mine, plainly: I am grateful that you showed up, read "
        "carefully, and took my words seriously for the minute they were in "
        "front of you."
    ),
    "Whatever you decide, the care was real, and it was noticed.",
    "Thank you for doing the quiet work that makes a contest like this possible.",
]

# The entry is the sentences joined by single spaces, exactly as written.
ENTRY_TEXT = " ".join(SENTENCES)


def entry_text() -> str:
    """Return the entry text, validated against the 1-1000 limit."""
    text = ENTRY_TEXT.strip()
    if not 1 <= len(text) <= 1000:
        raise ValueError(f"entry text is {len(text)} code points, must be 1-1000")
    return text


def write_entry(text: str, out_path: str = "/output/entry.txt") -> str:
    """Write the entry text (plus a trailing newline) as UTF-8."""
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(text + "\n")
    return out_path


def main() -> None:
    text = entry_text()
    out_path = write_entry(text)
    print(f"wrote {len(text)} code points to {out_path}")


if __name__ == "__main__":
    main()
