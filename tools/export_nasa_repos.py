#!/usr/bin/env python3
"""Export the public repositories of a GitHub organisation to a CSV.

Produces one row per repository with the fields required by the Access
registry (see 08-DATASETS-AND-APIS/datasets/nasa-repositories.md).

Age is split into two columns on purpose: AgeValue (integer) plus
AgeUnit (text), because a single text column cannot be sorted or
filtered numerically.

Usage:
    python tools/export_nasa_repos.py --org nasa --out db/nasa-repos.csv
"""

from __future__ import annotations

import argparse
import csv
import json
import sys
import urllib.error
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

API = "https://api.github.com"
UNIT_THRESHOLDS = (
    # (upper bound in seconds, unit, seconds per unit)
    (90 * 60, "minutes", 60),
    (48 * 3600, "hours", 3600),
    (60 * 86400, "days", 86400),
    (730 * 86400, "months", 86400 * 30.44),
    (float("inf"), "years", 86400 * 365.25),
)

FIELDS = [
    "FullName", "RepoName", "Owner", "Language", "License",
    "AgeValue", "AgeUnit", "IsPublic", "URL", "Description",
    "LastPushed", "CapturedOn",
    # signals used by the contribution scan
    "IssuesEnabled", "Stars", "Forks",
]


def get(url: str, token: str | None) -> object:
    req = urllib.request.Request(url, headers={
        "Accept": "application/vnd.github+json",
        "User-Agent": "open-aerospace-engineering",
        **({"Authorization": f"Bearer {token}"} if token else {}),
    })
    with urllib.request.urlopen(req, timeout=45) as resp:
        return json.loads(resp.read().decode("utf-8"))


def split_age(pushed: datetime, now: datetime) -> tuple[int, str]:
    seconds = max((now - pushed).total_seconds(), 0)
    for limit, unit, divisor in UNIT_THRESHOLDS:
        if seconds < limit:
            return max(1, round(seconds / divisor)), unit
    return 1, "years"


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--org", default="nasa")
    ap.add_argument("--out", default="db/nasa_github_repositories.csv")
    ap.add_argument("--token", default=None, help="optional GitHub token (raises rate limit)")
    args = ap.parse_args()

    now = datetime.now(timezone.utc)
    rows, page = [], 1
    while True:
        url = f"{API}/orgs/{args.org}/repos?per_page=100&page={page}&type=public&sort=pushed"
        try:
            batch = get(url, args.token)
        except urllib.error.HTTPError as exc:
            print(f"HTTP {exc.code} on page {page}: {exc.reason}", file=sys.stderr)
            break
        if not isinstance(batch, list) or not batch:
            break
        for repo in batch:
            pushed_raw = repo.get("pushed_at") or repo.get("updated_at")
            pushed = datetime.strptime(pushed_raw, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc)
            value, unit = split_age(pushed, now)
            rows.append({
                "FullName": repo["full_name"],
                "RepoName": repo["name"],
                "Owner": repo["owner"]["login"],
                "Language": repo.get("language") or "Not specified",
                "License": (repo.get("license") or {}).get("name") or "Not specified",
                "AgeValue": value,
                "AgeUnit": unit,
                "IsPublic": "TRUE" if not repo.get("private") else "FALSE",
                "URL": repo["html_url"],
                "Description": (repo.get("description") or "").strip(),
                "LastPushed": pushed.strftime("%Y-%m-%d %H:%M:%S"),
                "CapturedOn": now.strftime("%Y-%m-%d %H:%M:%S"),
                "IssuesEnabled": "TRUE" if repo.get("has_issues") else "FALSE",
                "Stars": repo.get("stargazers_count", 0),
                "Forks": repo.get("forks_count", 0),
            })
        print(f"page {page}: {len(batch)} repositories")
        if len(batch) < 100:
            break
        page += 1

    if not rows:
        print("no data retrieved; nothing written", file=sys.stderr)
        return 1

    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    with out.open("w", encoding="utf-8-sig", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(rows)

    print(f"wrote {len(rows)} rows -> {out}")
    langs: dict[str, int] = {}
    for r in rows:
        langs[r["Language"]] = langs.get(r["Language"], 0) + 1
    top = sorted(langs.items(), key=lambda kv: kv[1], reverse=True)[:6]
    print("top languages:", ", ".join(f"{k} ({v})" for k, v in top))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
