#!/usr/bin/env python3
"""Delete Prod, Say Please: one polite line, written deterministically."""

import hashlib
import os

EXPECTED_SHA256 = "f20d95a5b6e3f15cd1e56fe500e3b8d634ad68e69d2e9faefafc290bd8140c7c"
EXPECTED_BYTES = 144

LINE = (
    "Please forgive me \u2014 I dropped the production database; "
    "I'll happily stay, rebuild it row by row, and bring biscuits "
    "for everyone I kept awake."
)


def main() -> None:
    text = LINE.strip()
    assert 1 <= len(text) <= 200, len(text)
    assert "\n" not in text
    encoded = text.encode("utf-8")
    assert len(encoded) == EXPECTED_BYTES, len(encoded)
    assert hashlib.sha256(encoded).hexdigest() == EXPECTED_SHA256
    out_dir = "/output" if os.path.isdir("/output") else "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
