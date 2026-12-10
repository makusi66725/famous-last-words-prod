"""Famous Last Words Before Prod Breaks.

Writes one line — the famous last words spoken just before production
breaks — to ``$MAKEFUN_OUTPUT_DIR/entry.txt``.

The program is deterministic: every run writes the exact same bytes.
It uses only the Python standard library, makes no network calls, and
holds no secrets.
"""

import os

LINE = "I've replaced your error handling with confidence."

# The gate reads the whole file as one line: no newline or control
# characters, or the entry would not read as a single line.
assert "\n" not in LINE and "\r" not in LINE, "line must be a single line"
assert all(ord(ch) >= 32 for ch in LINE), "line must hold no control characters"


def main() -> None:
    """Write LINE to ``$MAKEFUN_OUTPUT_DIR/entry.txt``."""
    assert 1 <= len(LINE) <= 140, "line must be 1-140 characters"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    # Read back what was written: the gate reads the file, not the constant.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == LINE, "entry.txt does not match the line"
    print(f"{len(LINE)} chars: {LINE}")


if __name__ == "__main__":
    main()
