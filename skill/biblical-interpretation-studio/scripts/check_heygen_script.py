#!/usr/bin/env python3
"""Check the exact character count of a HeyGen narration script."""

from __future__ import annotations

import argparse
from pathlib import Path


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate a HeyGen script character limit.")
    parser.add_argument("script", type=Path, help="UTF-8 plain-text script")
    parser.add_argument("--max", dest="maximum", type=int, default=5000)
    parser.add_argument("--target", type=int, default=4800)
    args = parser.parse_args()

    text = args.script.read_text(encoding="utf-8")
    count = len(text)
    print(f"Characters (including spaces and line breaks): {count}")
    print(f"Maximum: {args.maximum}")

    if count > args.maximum:
        print(f"FAIL: shorten the script by at least {count - args.maximum} characters.")
        return 1
    if count > args.target:
        print(f"PASS: within the maximum, with {args.maximum - count} characters remaining.")
        print("CAUTION: the script is above the preferred safety target.")
        return 0

    print(f"PASS: {args.target - count} characters below the preferred target.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
