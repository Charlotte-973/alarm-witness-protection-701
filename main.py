#!/usr/bin/env python3
"""Write the alarm clock's one-line excuse (max 200 chars)."""
import os

LINE = (
    "Judge, I wasn't silent at 7 A.M. — I was in witness protection "
    "under his bed, where he kicked me yesterday at 7:01."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
