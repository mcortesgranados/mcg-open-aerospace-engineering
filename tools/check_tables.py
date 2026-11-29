#!/usr/bin/env python3
"""Check Markdown table column consistency (pipe counts per table row).

Usage: python tools/check_tables.py [--root PATH]
Exit code 0 when every table row in a block has the same pipe count.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

SKIP_DIRS = {".git", "node_modules", ".venv", "venv", "__pycache__", "dist", "build", "target"}


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", default=".")
    args = parser.parse_args()
    root = Path(args.root).resolve()

    problems = 0
    tables = 0
    for path in sorted(root.rglob("*.md")):
        if any(part in SKIP_DIRS for part in path.parts):
            continue
        in_fence = False
        prev_pipes = None
        for lineno, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
            stripped = line.strip()
            if stripped.startswith("```") or stripped.startswith("~~~"):
                in_fence = not in_fence
                prev_pipes = None
                continue
            if in_fence:
                continue
            if stripped.startswith("|"):
                # an escaped pipe (\|) is a literal inside a cell, not a separator
                pipes = len(re.findall(r"(?<!\\)\|", stripped))
                if prev_pipes is None:
                    tables += 1
                elif pipes != prev_pipes:
                    print(f"{path.relative_to(root)}:{lineno}: {pipes} pipes, expected {prev_pipes}")
                    problems += 1
                prev_pipes = pipes
            else:
                prev_pipes = None

    print(f"Tables found: {tables} · inconsistencies: {problems}")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
