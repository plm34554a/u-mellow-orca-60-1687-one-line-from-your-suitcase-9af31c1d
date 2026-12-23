#!/usr/bin/env python3
"""One Line From Your Suitcase After the Trip.

Writes one line, spoken by the suitcase right after the trip, to
/output/entry.txt (UTF-8, one line, 1-160 characters). Pure stdlib.
Honours OUTPUT_DIR when set (for local testing); otherwise /output,
falling back to the current directory if /output is not writable.
"""
import os

LINE = (
    "You sat on me to zip me shut, then left me by the door for a week "
    "with your damp swimsuit inside. It's growing something."
)


def main():
    # Gate guard: one visible line, 1-160 characters, no padding.
    # Reject line breaks, tabs, and other control characters so a
    # future edit cannot smuggle hidden formatting into entry.txt.
    assert 1 <= len(LINE) <= 160, len(LINE)
    assert LINE.strip() == LINE
    assert all(ch.isprintable() and ch not in "\r\n\t" for ch in LINE)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        path = "./entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    os.chmod(path, 0o644)
    print(f"wrote {path}: {len(LINE)} characters")


if __name__ == "__main__":
    main()
