"""The Friday Ship Lie-Off entry.

Writes the one-line entry to $MAKEFUN_OUTPUT_DIR/entry.txt with no
trailing newline. Standard library only.
"""

import os

LINE = "It's 4:58 on a Friday, it's just a config change, and if it breaks, nobody will notice until Monday, which is basically a rollback plan."

assert 1 <= len(LINE) <= 140, f"entry must be 1-140 chars, got {len(LINE)}"
assert LINE == LINE.strip(), "entry must not have leading/trailing whitespace"
assert "\n" not in LINE and "\r" not in LINE, "entry must be a single line"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
