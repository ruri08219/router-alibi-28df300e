#!/usr/bin/env python3
"""The Router's Alibi — make.fun entry.

Writes one funny line, the WiFi router's excuse for dropping the connection
at the worst possible moment, to /output/entry.txt.

The line (120 chars):
    Sorry — I dropped you mid-boss-fight because the microwave asked me to
    dance, and honestly, it leads better than you do.
"""

import hashlib
import os
import sys

ENTRY = (
    "Sorry \u2014 I dropped you mid-boss-fight because the microwave asked me "
    "to dance, and honestly, it leads better than you do."
)
OUTPUT_PATH = "/output/entry.txt"


def main() -> int:
    # Gate: 1 to 140 characters, a single line, not only whitespace.
    if not ENTRY or ENTRY != ENTRY.strip():
        print("error: entry is empty or has surrounding whitespace", file=sys.stderr)
        return 1
    if len(ENTRY) > 140:
        print(f"error: entry is {len(ENTRY)} chars, over the 140 limit", file=sys.stderr)
        return 1
    if "\n" in ENTRY or "\r" in ENTRY:
        print("error: entry must be a single line", file=sys.stderr)
        return 1

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(OUTPUT_PATH, 0o644)

    # Read-back verification: what is on disk must be exactly the entry,
    # byte for byte, valid UTF-8, with no trailing newline added.
    with open(OUTPUT_PATH, "rb") as f:
        raw = f.read()
    on_disk = raw.decode("utf-8")  # raises on invalid UTF-8
    if on_disk != ENTRY:
        print("error: read-back mismatch", file=sys.stderr)
        return 1
    if raw.endswith(b"\n"):
        print("error: trailing newline was added", file=sys.stderr)
        return 1
    mode = oct(os.stat(OUTPUT_PATH).st_mode & 0o777)
    if mode != "0o644":
        print(f"error: mode is {mode}, expected 0o644", file=sys.stderr)
        return 1

    digest = hashlib.sha256(ENTRY.encode("utf-8")).hexdigest()
    print(f"chars: {len(ENTRY)}")
    print(f"bytes: {len(raw)}")
    print(f"entry: {ENTRY}")
    print(f"sha256: {digest}")
    print(f"wrote {OUTPUT_PATH} (mode 0644, verified)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
