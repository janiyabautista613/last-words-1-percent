#!/usr/bin/env python3
"""Last Words at 1 Percent — one line of last words from a phone at 1% battery.

Writes the line to /output/entry.txt (or MAKEFUN_OUTPUT_DIR / OUTPUT_DIR).
"""
import os

LINE = "The Wi-Fi password dies with me. It was 'password123' all along \u2014 tell the router I never loved it."


def main() -> None:
    out_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
