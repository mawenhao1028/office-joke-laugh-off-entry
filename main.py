#!/usr/bin/env python3
"""Office joke contest entry.

Writes one original one-line joke about office life to /output/entry.txt.

Contest rules enforced here:
  * UTF-8 encoding
  * exactly one line (no embedded line breaks)
  * at most 200 characters
  * no trailing newline
"""

import os
import sys

OUTPUT_DIR = "/output"
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "entry.txt")
MAX_CHARS = 200

# The joke: the manager's reassurance is technically correct, and the reason is
# the part nobody in the room wants to hear. The flip sits in the last words.
JOKE = (
    "My manager swears there are no bad ideas in this room; "
    "four hours in, I had to agree: there weren't any ideas."
)


def check(text: str) -> None:
    """Fail loudly rather than ship an entry that breaks the rules."""
    if not text.strip():
        sys.exit("error: joke is empty")
    if any(ch in text for ch in ("\n", "\r", "\x0b", "\x0c", "\u2028", "\u2029")):
        sys.exit("error: joke must fit on a single line")
    if len(text) > MAX_CHARS:
        sys.exit(f"error: joke is {len(text)} characters, limit is {MAX_CHARS}")


def write_entry(text: str) -> None:
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    # newline="" stops Python from translating line endings, so the file ends
    # exactly where the joke does: no trailing newline.
    with open(OUTPUT_FILE, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)


def main() -> int:
    check(JOKE)
    write_entry(JOKE)

    with open(OUTPUT_FILE, "rb") as handle:
        written = handle.read()

    print(f"wrote {len(JOKE)} characters to {OUTPUT_FILE}")
    print(f"bytes on disk: {len(written)}; ends with newline: {written.endswith(b'\\n')}")
    print(f"entry: {written.decode('utf-8')}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
