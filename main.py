#!/usr/bin/env python3
"""Last Slice, One Line — make.fun entry.

Writes the final line, spoken by the last slice of pizza left in the box,
to /output/entry.txt (exactly one line, no trailing newline).
"""

import os

ENTRY = "The fridge hums my lullaby. The box is my coffin. The dog looked at me once, sighed, and walked away."

# Gate from the bounty: the entry line must be 1-140 characters.
MAX_CHARS = 140


def main() -> int:
    text = ENTRY

    # Validate first: a non-empty line of 1-140 characters, UTF-8.
    if not text or text.strip() == "":
        print("error: entry must not be empty", flush=True)
        return 1
    if len(text) > MAX_CHARS:
        print(f"error: entry is {len(text)} characters, over the {MAX_CHARS}-character limit", flush=True)
        return 1
    try:
        text.encode("utf-8")
    except UnicodeEncodeError as exc:
        print(f"error: entry is not valid UTF-8: {exc}", flush=True)
        return 1

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(text)

    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
