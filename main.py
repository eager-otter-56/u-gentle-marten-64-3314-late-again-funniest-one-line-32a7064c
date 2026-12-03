#!/usr/bin/env python3
"""Late Again: Funniest One-Line Excuse — entry writer.

Writes the one-line excuse to entry.txt in MAKEFUN_OUTPUT_DIR
(default /output). Gate: UTF-8 text, 1 to 159 characters, one line,
not only whitespace.
"""
import os
import stat

# Final (post-diagnosis merge): both Groq judges agreed the draft's
# three-step approve -> deny -> appeal chain was wordy legalistic filler.
# Cut the approval step and the "still in session" clause; kept the
# self-denial premise and the strongest closer. 133 chars.
TEXT = (
    "Sorry I'm late: I denied my own work-from-home request for lack of "
    "evidence, and until the appeal is heard, I'm legally not here yet."
)


def main() -> None:
    text = TEXT.strip()
    assert 1 <= len(text) <= 159, f"gate: {len(text)} chars out of range"
    assert "\n" not in text and text, "gate: must be one non-blank line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    os.chmod(path, 0o644)
    print(f"wrote {path} ({len(text)} chars)")


if __name__ == "__main__":
    main()
