#!/usr/bin/env python3
"""Validate relative links and heading anchors in repository Markdown files.

Checks, for every *.md file:
  * relative links (files and directories) resolve to an existing path
  * fragment links (#anchor) resolve to a heading slug in the target document
  * external links are listed (not fetched) so a separate checker can verify them

GitHub-style slugs are emulated: lowercase, drop characters that are not
word characters, spaces or hyphens, then replace spaces with hyphens.

Usage:
    python tools/check_links.py [--root PATH] [--quiet]

Exit code 0 when every relative link resolves, 1 otherwise.
"""

from __future__ import annotations

import argparse
import re
import sys
import unicodedata
from pathlib import Path

LINK_RE = re.compile(r"(?<!\!)\[(?P<text>[^\]]*)\]\((?P<target>[^)\s]+)(?:\s+\"[^\"]*\")?\)")
HEADING_RE = re.compile(r"^(?P<hashes>#{1,6})\s+(?P<title>.+?)\s*#*\s*$")
FENCE_RE = re.compile(r"^\s*(```|~~~)")
INLINE_CODE_RE = re.compile(r"`[^`]*`")

SKIP_DIRS = {".git", "node_modules", ".venv", "venv", "__pycache__", "dist", "build", "target"}


def slugify(title: str) -> str:
    """Approximate GitHub's heading slug generation."""
    text = title.strip().lower()
    text = re.sub(r"`", "", text)
    keep = []
    for ch in text:
        if ch.isalnum() or ch in {" ", "-", "_"}:
            keep.append(ch)
        elif unicodedata.combining(ch):
            keep.append(ch)
    text = "".join(keep)
    # GitHub replaces each space with a hyphen individually, so removed
    # punctuation between two words leaves a double hyphen.
    return text.strip().replace(" ", "-")


def headings(path: Path) -> set[str]:
    """Collect heading slugs from a Markdown file, ignoring fenced code blocks."""
    slugs: set[str] = set()
    in_fence = False
    for line in path.read_text(encoding="utf-8", errors="replace").splitlines():
        if FENCE_RE.match(line):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        match = HEADING_RE.match(line)
        if match:
            slugs.add(slugify(match.group("title")))
    return slugs


def strip_code(text: str) -> str:
    """Remove fenced code blocks and inline code so links inside them are ignored."""
    out, in_fence = [], False
    for line in text.splitlines():
        if FENCE_RE.match(line):
            in_fence = not in_fence
            out.append("")
            continue
        out.append("" if in_fence else INLINE_CODE_RE.sub("", line))
    return "\n".join(out)


def iter_markdown(root: Path):
    for path in sorted(root.rglob("*.md")):
        if any(part in SKIP_DIRS for part in path.parts):
            continue
        yield path


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", default=".", help="repository root (default: .)")
    parser.add_argument("--quiet", action="store_true", help="only print problems")
    args = parser.parse_args()

    root = Path(args.root).resolve()
    md_files = list(iter_markdown(root))
    slug_cache: dict[Path, set[str]] = {}
    errors: list[str] = []
    external: list[tuple[Path, str]] = []
    checked = 0

    for path in md_files:
        text = strip_code(path.read_text(encoding="utf-8", errors="replace"))
        for match in LINK_RE.finditer(text):
            target = match.group("target").strip()
            if target.startswith(("http://", "https://", "mailto:", "tel:")):
                external.append((path, target))
                continue
            if target.startswith("#"):
                fragment, target_path = target[1:], path
            elif "#" in target:
                rel, fragment = target.split("#", 1)
                target_path = (path.parent / rel).resolve()
            else:
                fragment, target_path = "", (path.parent / target).resolve()

            checked += 1
            if not target_path.exists():
                errors.append(f"{path.relative_to(root)} -> missing path: {target}")
                continue
            if fragment:
                if target_path.suffix.lower() != ".md":
                    continue
                slugs = slug_cache.setdefault(target_path, headings(target_path))
                if fragment.lower() not in slugs:
                    errors.append(
                        f"{path.relative_to(root)} -> missing anchor: {target}"
                    )

    if not args.quiet:
        print(f"Markdown files scanned : {len(md_files)}")
        print(f"Relative links checked : {checked}")
        print(f"External links listed  : {len(external)} (not fetched)")

    if errors:
        print(f"\n{len(errors)} problem(s):")
        for err in errors:
            print(f"  - {err}")
        return 1

    print("\nOK: all relative links and anchors resolve.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
