#!/usr/bin/env python3
"""Entry for 'Late Again: Funniest One-Line Excuse'.

Writes the one-line excuse to entry.txt in MAKEFUN_OUTPUT_DIR.
"""

import os
import stat

ENTRY = (
    "Sorry I'm late, I gave a lost tourist directions, he squinted "
    "at my shoes, and I had to walk three blocks the wrong way to "
    "prove I'm local."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)

    # Gate: 1-159 chars, single non-blank line.
    # The approved v2 text is exactly 139 chars; pin it so any edit
    # that changes the wording fails instead of shipping silently.
    assert len(ENTRY) == 139, f"entry length {len(ENTRY)} != 139"
    assert 1 <= len(ENTRY) <= 159, f"entry length {len(ENTRY)} out of range"
    assert ENTRY.strip(), "entry must not be blank"
    assert "\n" not in ENTRY, "entry must be a single line"

    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    os.chmod(path, 0o644)

    # Readback check: what landed on disk must be exactly the entry.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == ENTRY + "\n", "readback mismatch"
    assert stat.S_IMODE(os.stat(path).st_mode) == 0o644, "mode must be 0644"


if __name__ == "__main__":
    main()
