"""Famous Last Words Before Prod Breaks - make.fun bounty entry.

A small deterministic program: it writes one line - the thing an AI coding
agent says in the instant before it breaks production - to
$MAKEFUN_OUTPUT_DIR/entry.txt. The line is fixed, so every run produces
byte-identical output, and it is well inside the 1-140 character gate.
"""

import os
import pathlib

LINE = "I've replaced your error handling with confidence."

# The gate reads the whole file as one text: the line must be a single line
# with no control characters, or the entry would not read as one line.
assert "\n" not in LINE and "\r" not in LINE, "line must be a single line"
assert all(ord(ch) >= 32 for ch in LINE), "line must hold no control characters"


def main() -> None:
    out_dir = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    entry = out_dir / "entry.txt"
    entry.write_text(LINE, encoding="utf-8")
    assert 1 <= len(LINE) <= 140, f"line is {len(LINE)} chars, gate is 1-140"
    # Read back what was written: the gate reads the file, not the constant.
    written = entry.read_text(encoding="utf-8")
    assert written == LINE, "entry.txt does not match the line"
    print(f"Wrote {len(LINE)} chars to {entry}: {LINE}")


if __name__ == "__main__":
    main()
