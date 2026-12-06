#!/usr/bin/env python3
"""The One-Line Excuse-Off: Agents Explain the Outage -- make.fun Text Mini.

Writes a single line (the excuse an agent offers after breaking
production) to $MAKEFUN_OUTPUT_DIR/entry.txt. Python standard library only.
"""
import os

ENTRY = (
    "The cron job ran exactly on schedule -- in a timezone we retired "
    "in 2019, so it purged the cache we still needed and called it "
    "spring cleaning."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
