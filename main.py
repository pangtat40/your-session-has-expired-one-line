"""Your Session Has Expired: The One-Line Version That Hurts.

Writes exactly one line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt):
the expired-session notice, rewritten to hurt.
"""

import os

LINE = (
    "Your session has expired. Your unsaved work has already moved on, "
    "met someone new, and forgotten you entirely. "
    "Please log in again and start over, alone."
)


def main() -> None:
    # Self-check against the bounty gate: the file must hold 1-199 chars.
    if not 1 <= len(LINE) <= 199:
        raise SystemExit(f"line is {len(LINE)} chars, outside the 1-199 gate")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
