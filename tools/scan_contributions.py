#!/usr/bin/env python3
"""Scan NASA repositories for a contribution contract.

Answers one question per repository: *does this project publish how an outsider
can contribute, and is there a channel to do it?* Three files are probed on
raw.githubusercontent.com (no API quota, no token) and combined with the
has_issues flag already present in the CSV.

Signals
    contributing      CONTRIBUTING.md, .github/CONTRIBUTING.md, docs/CONTRIBUTING.md
    code of conduct   CODE_OF_CONDUCT.md, .github/CODE_OF_CONDUCT.md
    governance        GOVERNANCE.md, .github/GOVERNANCE.md
    issues            from the GitHub API listing (has_issues)

Status derived from them
    open         contributing + code of conduct + issues   -> an outsider can act
    documented   contributing + issues, no code of conduct
    gated        contributing, issues disabled             -> guidance without a channel
    silent       issues enabled but no contributing guide  -> channel without guidance
    closed       neither                                   -> published, not maintained

Usage
    python tools/scan_contributions.py                     # full scan, cached
    python tools/scan_contributions.py --limit 50          # partial run
    python tools/scan_contributions.py --refresh-days 0    # ignore cache

Writes db/nasa_github_repositories_enriched.csv and caches raw probes in
db/contribution_cache.json so a re-run costs nothing.
"""

from __future__ import annotations

import argparse
import csv
import json
import random
import sys
import time
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime, timezone
from pathlib import Path

RAW = "https://raw.githubusercontent.com"
ROOT_PATHS = {
    "contributing": ["CONTRIBUTING.md"],
    "coc": ["CODE_OF_CONDUCT.md"],
    "governance": ["GOVERNANCE.md"],
}
FALLBACK_PATHS = {
    "contributing": [".github/CONTRIBUTING.md", "docs/CONTRIBUTING.md"],
    "coc": [".github/CODE_OF_CONDUCT.md"],
    "governance": [".github/GOVERNANCE.md"],
}
EXTRA_COLUMNS = [
    "HasContributing", "HasCodeOfConduct", "HasGovernance",
    "ContributionScore", "ContributionStatus", "ContributionChecked",
]


def head(url: str, timeout: float = 8.0) -> int | None:
    """Return the HTTP status, or None when the host refuses to answer."""
    req = urllib.request.Request(url, method="HEAD", headers={"User-Agent": "open-aerospace-engineering"})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            return resp.status
    except urllib.error.HTTPError as exc:
        if exc.code == 429:
            time.sleep(2 + random.random())
            try:
                with urllib.request.urlopen(req, timeout=timeout) as resp:
                    return resp.status
            except urllib.error.HTTPError as inner:
                return inner.code
        return exc.code
    except Exception:
        return None


def exists(repo: str, path: str) -> bool:
    status = head(f"{RAW}/{repo}/HEAD/{path}")
    if status is None:
        return False
    if status == 429:
        time.sleep(3)
        status = head(f"{RAW}/{repo}/HEAD/{path}")
    return status == 200


def probe_repo(repo: str) -> dict:
    found = {}
    for key, paths in ROOT_PATHS.items():
        hit = any(exists(repo, p) for p in paths)
        if not hit:
            hit = any(exists(repo, p) for p in FALLBACK_PATHS[key])
        found[key] = hit
    return found


def status_of(contributing: bool, coc: bool, issues: bool) -> str:
    if contributing and coc and issues:
        return "open"
    if contributing and issues:
        return "documented"
    if contributing and not issues:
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
    ap.add_argument("--limit", type=int, default=0, help="scan at most N repositories (0 = all)")
    ap.add_argument("--refresh-days", type=int, default=30)
    args = ap.parse_args()

    rows = list(csv.DictReader(Path(args.csv).open(encoding="utf-8-sig")))
    if not rows:
        print("empty input", file=sys.stderr)
        return 1

    cache_path = Path(args.cache)
    cache: dict[str, dict] = {}
    if cache_path.exists():
        cache = json.loads(cache_path.read_text(encoding="utf-8"))

    now = datetime.now(timezone.utc)
    due, fresh = [], 0
    for row in rows:
        entry = cache.get(row["FullName"])
        if entry:
            checked = datetime.fromisoformat(entry["checked"])
            if (now - checked).days < args.refresh_days:
                fresh += 1
                continue
        due.append(row["FullName"])

    # most-starred first, so a partial run still covers what people actually look at
    stars = {r["FullName"]: int(r.get("Stars") or 0) for r in rows}
    due.sort(key=lambda name: stars.get(name, 0), reverse=True)
    if args.limit:
        due = due[: args.limit]

    print(f"repositories: {len(rows)} | cached: {fresh} | to scan: {len(due)}")

    if due:
        started = time.time()
        done = 0
        with ThreadPoolExecutor(max_workers=args.workers) as pool:
            futures = {pool.submit(probe_repo, name): name for name in due}
            for future in as_completed(futures):
                name = futures[future]
                try:
                    found = future.result()
                except Exception as exc:                      # never abort the whole scan
                    print(f"  ! {name}: {exc}", file=sys.stderr)
                    continue
                cache[name] = {**found, "checked": now.isoformat(timespec="seconds")}
                done += 1
                if done % 50 == 0:
                    cache_path.parent.mkdir(parents=True, exist_ok=True)
                    cache_path.write_text(json.dumps(cache, indent=0), encoding="utf-8")
                    rate = done / max(time.time() - started, 0.001)
                    print(f"  {done}/{len(due)} scanned ({rate:.1f}/s)")

        cache_path.parent.mkdir(parents=True, exist_ok=True)
        cache_path.write_text(json.dumps(cache, indent=0), encoding="utf-8")

    fieldnames = list(rows[0].keys()) + EXTRA_COLUMNS
    counts: dict[str, int] = {}
    enriched = []
    for row in rows:
        entry = cache.get(row["FullName"])
        if not entry:
            for col in EXTRA_COLUMNS:
                row[col] = ""
            row["ContributionStatus"] = "unscanned"
            counts["unscanned"] = counts.get("unscanned", 0) + 1
            enriched.append(row)
            continue

        issues = row.get("IssuesEnabled") == "TRUE"
        score = sum([bool(entry["contributing"]), bool(entry["coc"]), bool(entry["governance"]), issues])
        status = status_of(bool(entry["contributing"]), bool(entry["coc"]), issues)
        row["HasContributing"] = "TRUE" if entry["contributing"] else "FALSE"
        row["HasCodeOfConduct"] = "TRUE" if entry["coc"] else "FALSE"
        row["HasGovernance"] = "TRUE" if entry["governance"] else "FALSE"
        row["ContributionScore"] = score
        row["ContributionStatus"] = status
        row["ContributionChecked"] = entry["checked"][:10]
        counts[status] = counts.get(status, 0) + 1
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

    ranked = sorted(
        (r for r in enriched if r["ContributionStatus"] in ("open", "documented")),
        key=lambda r: (-int(r["ContributionScore"]), -int(r.get("Stars") or 0)),
    )
    print("\ntop 15 candidates for an outside contribution:")
    for r in ranked[:15]:
        print(f"  {r['ContributionScore']}  {r['FullName']:<34} {r['Language'][:14]:<14} {r['Stars']:>6}★  {r['ContributionStatus']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
