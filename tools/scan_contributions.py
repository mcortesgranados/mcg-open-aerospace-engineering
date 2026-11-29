#!/usr/bin/env python3
"""Scan NASA repositories for a contribution contract.

Answers one question per repository: *does this project publish how an outsider
can contribute, and is there a channel to do it?*

Signals
    guide             CONTRIBUTING.md, .github/CONTRIBUTING.md, docs/CONTRIBUTING.md
                      or, failing those, imperative guidance inside README.md
    code of conduct   CODE_OF_CONDUCT.md, .github/CODE_OF_CONDUCT.md
    governance        GOVERNANCE.md, .github/GOVERNANCE.md
    issues            has_issues from the GitHub API listing

Status
    open         guide + code of conduct + issues
    documented   guide + issues, no code of conduct
    gated        guide, issues disabled
    silent       issues enabled, no guide found anywhere
    closed       neither

README fallback
    A first version probed only the conventional files and labelled 513
    repositories "silent". A sample of 40 showed 15 % do document contributions in
    the README (nasa/astrobee, nasa/XPlaneConnect, nasa/apod-api, nasa/stitchee),
    so the scanner now reads the README when CONTRIBUTING.md is absent and records
    where the guide was found in GuideSource.

    The phrase list is deliberately imperative and excludes the bare stem
    "contribut", which matched "Contributors" thank-you tables in three of six
    sampled hits.

Usage
    python tools/scan_contributions.py                  # full scan, cached
    python tools/scan_contributions.py --limit 50       # partial, most-starred first
    python tools/scan_contributions.py --refresh-days 0 # ignore cache
"""

from __future__ import annotations

import argparse
import csv
import json
import random
import re
import sys
import time
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime, timezone
from pathlib import Path

RAW = "https://raw.githubusercontent.com"

GUIDE_PATH = "CONTRIBUTING.md"
COC_PATHS = ["CODE_OF_CONDUCT.md", ".github/CODE_OF_CONDUCT.md"]
GOVERNANCE_PATHS = ["GOVERNANCE.md", ".github/GOVERNANCE.md"]
GUIDE_ALT_PATHS = [".github/CONTRIBUTING.md", "docs/CONTRIBUTING.md"]

# Heading must name the act, not the people: "Contributors" is a credit list.
README_HEADING = re.compile(
    r"(?im)^#{1,4}\s*(contributing|contribute|contributions|how to contribute|"
    r"pull requests?|development|developer guide)\s*$"
)
README_PHRASE = re.compile(
    r"(?i)(contributions? (are|is) (welcome|encouraged)|we (welcome|accept) (contributions|pull requests)|"
    r"(please )?submit (a )?pull requests?|open (a )?pull request|pull requests? (are|will be) "
    r"(welcome|reviewed|accepted|considered)|feel free to (open|submit) a pull request)"
)

EXTRA_COLUMNS = [
    "HasContributing", "HasCodeOfConduct", "HasGovernance",
    "GuideSource", "ContributionScore", "ContributionStatus", "ContributionChecked",
]


def fetch(url: str, timeout: float = 12.0) -> tuple[int | None, str]:
    req = urllib.request.Request(url, headers={"User-Agent": "open-aerospace-engineering"})
    for attempt in range(2):
        try:
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                return resp.status, resp.read().decode("utf-8", "replace")
        except urllib.error.HTTPError as exc:
            if exc.code == 429 and attempt == 0:
                time.sleep(2 + random.random())
                continue
            return exc.code, ""
        except Exception:
            return None, ""
    return None, ""


def exists(repo: str, path: str) -> bool:
    status, _ = fetch(f"{RAW}/{repo}/HEAD/{path}", timeout=8.0)
    return status == 200


def readme_guidance(repo: str) -> tuple[bool, str, str]:
    """Return (found, evidence, readme_len)."""
    status, text = fetch(f"{RAW}/{repo}/HEAD/README.md")
    if status != 200 or not text:
        return False, "", ""

    heading = README_HEADING.search(text)
    if heading:
        start = max(0, heading.start())
        return True, re.sub(r"\s+", " ", text[start:start + 140]).strip(), str(len(text))

    phrase = README_PHRASE.search(text)
    if phrase:
        start = max(0, phrase.start() - 30)
        return True, re.sub(r"\s+", " ", text[start:start + 140]).strip(), str(len(text))

    return False, "", str(len(text))


def probe_repo(repo: str, prior: dict | None) -> dict:
    """Probe a repository, reusing prior file results when they exist."""
    base = prior or {}
    contributing = base.get("contributing")
    coc = base.get("coc")
    governance = base.get("governance")

    if contributing is None:
        contributing = exists(repo, GUIDE_PATH) or any(exists(repo, p) for p in GUIDE_ALT_PATHS)
    if coc is None:
        coc = any(exists(repo, p) for p in COC_PATHS)
    if governance is None:
        governance = any(exists(repo, p) for p in GOVERNANCE_PATHS)

    readme_hit = base.get("readme")
    evidence = base.get("readme_evidence", "")

    if not contributing and readme_hit is None:
        readme_hit, evidence, _ = readme_guidance(repo)
    readme_hit = bool(readme_hit)

    if contributing:
        source = "CONTRIBUTING.md"
    elif readme_hit:
        source = "README.md"
    else:
        source = "none"

    return {
        "contributing": bool(contributing),
        "coc": bool(coc),
        "governance": bool(governance),
        "readme": readme_hit,
        "readme_evidence": evidence,
        "guide_source": source,
    }


def status_of(guide: bool, coc: bool, issues: bool) -> str:
    if guide and coc and issues:
        return "open"
    if guide and issues:
        return "documented"
    if guide and not issues:
        return "gated"
    if issues:
        return "silent"
    return "closed"


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--csv", default="db/nasa_github_repositories.csv")
    ap.add_argument("--out", default="db/nasa_github_repositories_enriched.csv")
    ap.add_argument("--cache", default="db/contribution_cache.json")
    ap.add_argument("--workers", type=int, default=8)
    ap.add_argument("--limit", type=int, default=0)
    ap.add_argument("--refresh-days", type=int, default=30)
    args = ap.parse_args()

    rows = list(csv.DictReader(Path(args.csv).open(encoding="utf-8-sig")))
    if not rows:
        print("empty input", file=sys.stderr)
        return 1

    cache_path = Path(args.cache)
    cache: dict[str, dict] = json.loads(cache_path.read_text(encoding="utf-8")) if cache_path.exists() else {}

    now = datetime.now(timezone.utc)
    due, fresh = [], 0
    for row in rows:
        entry = cache.get(row["FullName"])
        if entry and "guide_source" in entry:
            checked = datetime.fromisoformat(entry["checked"])
            if (now - checked).days < args.refresh_days:
                fresh += 1
                continue
        due.append(row["FullName"])

    stars = {r["FullName"]: int(r.get("Stars") or 0) for r in rows}
    due.sort(key=lambda name: stars.get(name, 0), reverse=True)
    if args.limit:
        due = due[: args.limit]

    print(f"repositories: {len(rows)} | cached: {fresh} | to scan: {len(due)}")

    if due:
        started = time.time()
        done = 0
        with ThreadPoolExecutor(max_workers=args.workers) as pool:
            futures = {pool.submit(probe_repo, name, cache.get(name)): name for name in due}
            for future in as_completed(futures):
                name = futures[future]
                try:
                    result = future.result()
                except Exception as exc:
                    print(f"  ! {name}: {exc}", file=sys.stderr)
                    continue
                cache[name] = {**result, "checked": now.isoformat(timespec="seconds")}
                done += 1
                if done % 50 == 0:
                    cache_path.parent.mkdir(parents=True, exist_ok=True)
                    cache_path.write_text(json.dumps(cache, indent=0), encoding="utf-8")
                    print(f"  {done}/{len(due)} scanned ({done / max(time.time() - started, 0.001):.1f}/s)")

        cache_path.parent.mkdir(parents=True, exist_ok=True)
        cache_path.write_text(json.dumps(cache, indent=0), encoding="utf-8")

    fieldnames = list(rows[0].keys()) + EXTRA_COLUMNS
    counts: dict[str, int] = {}
    sources: dict[str, int] = {}
    enriched = []

    for row in rows:
        entry = cache.get(row["FullName"])
        if not entry or "guide_source" not in entry:
            for col in EXTRA_COLUMNS:
                row[col] = ""
            row["ContributionStatus"] = "unscanned"
            counts["unscanned"] = counts.get("unscanned", 0) + 1
            enriched.append(row)
            continue

        issues = row.get("IssuesEnabled") == "TRUE"
        guide = bool(entry.get("contributing")) or bool(entry.get("readme"))
        score = sum([guide, bool(entry["coc"]), bool(entry["governance"]), issues])
        status = status_of(guide, bool(entry["coc"]), issues)

        row["HasContributing"] = "TRUE" if entry["contributing"] else "FALSE"
        row["HasCodeOfConduct"] = "TRUE" if entry["coc"] else "FALSE"
        row["HasGovernance"] = "TRUE" if entry["governance"] else "FALSE"
        row["GuideSource"] = entry["guide_source"]
        row["ContributionScore"] = score
        row["ContributionStatus"] = status
        row["ContributionChecked"] = entry["checked"][:10]

        counts[status] = counts.get(status, 0) + 1
        sources[entry["guide_source"]] = sources.get(entry["guide_source"], 0) + 1
        enriched.append(row)

    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    with out.open("w", encoding="utf-8-sig", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(enriched)

    print(f"\nwrote {len(enriched)} rows -> {out}")
    for key in ("open", "documented", "silent", "gated", "closed", "unscanned"):
        if key in counts:
            print(f"  {key:<11} {counts[key]:>4}")
    print("  guide source:", ", ".join(f"{k}={v}" for k, v in sorted(sources.items())))

    recovered = [r for r in enriched if r.get("GuideSource") == "README.md"]
    print(f"\nrecovered from README (previously labelled silent): {len(recovered)}")
    for r in sorted(recovered, key=lambda r: -int(r.get("Stars") or 0))[:12]:
        print(f"  {r['FullName']:<34} {r['Stars']:>6}*  {r['ContributionStatus']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
