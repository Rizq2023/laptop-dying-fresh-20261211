#!/usr/bin/env python3
"""Last words of a laptop dying at 1% battery.

The program writes a single 52-character line to /output/entry.txt.
The laptop's final act: it sends its owner's unsent resignation draft
to the boss, so the last word of the line is the filename of a decision
the owner never made — now made, and impossible to take back.
"""

import os

LINE = "1%. I just sent your boss 'resignation_FINAL_maybe'."


def validate(line: str) -> str:
    """Enforce the bounty gate before anything is written.

    The gate only accepts UTF-8 text of 1 to 120 characters that is not
    only whitespace, so refuse loudly here instead of handing the grader
    an invalid file. The judged text must be byte-for-byte the line
    above: no trailing newline and no extra whitespace are added.
    """
    if not (1 <= len(line) <= 120):
        raise ValueError(f"entry must be 1-120 characters, got {len(line)}")
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    return line


def main() -> None:
    line = validate(LINE)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line)
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != line:
        raise ValueError("read-back mismatch: entry.txt differs from the line")
    print(f"wrote {len(line)} characters to {path}")


if __name__ == "__main__":
    main()
