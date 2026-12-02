#!/usr/bin/env python3
"""Write one dossier per repository currently classified `silent`.

Each file answers the same three questions for a different repository: why it is
silent, what is particular about it, and whether an issue is worth filing — with a
ready-to-paste draft when it is, and a stated reason when it is not.

The diagnosis uses only evidence already collected by export_nasa_repos.py and
scan_contributions.py (license label, issue tracker, guide source, last push). No
API quota is spent here. What that means is spelled out in every file under
"What was not checked": the git tree, the pull-request history and the funding
line were not inspected, so a dossier is a screening document, not a verdict.

Usage
    python tools/generate_silent_dossiers.py
    python tools/generate_silent_dossiers.py --out docs/issues/silent
"""

from __future__ import annotations

import argparse
import csv
import json
from datetime import datetime, timezone
from pathlib import Path

UNIT_DAYS = {"minutes": 1 / 1440, "hours": 1 / 24, "days": 1, "weeks": 7, "months": 30.44, "years": 365.25}


def age_days(row: dict) -> float | None:
    unit = (row.get("AgeUnit") or "").strip()
    try:
        value = float(row.get("AgeValue") or "")
    except ValueError:
        return None
    factor = UNIT_DAYS.get(unit)
    return None if factor is None else value * factor


def slug(full_name: str) -> str:
    return full_name.replace("/", "__")


def license_state(row: dict) -> str:
    """missing = no file detected; unknown = a file exists but GitHub cannot classify it;
    named = a recognised license."""
    label = (row.get("License") or "Not specified").strip()
    if label == "Not specified":
        return "missing"
    if label.lower() == "other":
        return "unknown"
    return "named"

def diagnose(row: dict, days: float | None) -> tuple[str, str, bool]:
    """Return (bucket, action, file_issue)."""
    licensed = license_state(row) != "missing"

    if days is None:
        return "unknown", "Activity date missing; check the repository before filing anything.", False
    if days > 730:
        return "abandoned", (
            "Do not file. Nothing has been pushed in over two years, so a documentation request "
            "would land in an unattended tracker. Fork and cite instead."
        ), False
    if not licensed and days <= 365:
        return "no-license-active", (
            "File the license issue first: without a root license the repository is all rights "
            "reserved, which blocks reuse and blocks accepting contributions at all. Offer the "
            "contribution guide only as a second, smaller ask."
        ), True
    if not licensed and days <= 730:
        return "no-license-dormant", (
            "Low priority. The license gap is real but the repository is quiet; file only if you "
            "actually intend to use the code."
        ), True
    if licensed and days <= 365:
        return "licensed-active", (
            "Offer a contribution guide. The license already permits reuse, so the only missing "
            "piece is the process; a short PR is the natural form."
        ), True
    return "licensed-dormant", (
        "Low priority. Licensed but quiet; a guide adds little at this activity level."
    ), True


def particularity(row: dict, days: float | None) -> list[str]:
    out = []
    licensed = license_state(row) != "missing"
    state = license_state(row)
    if state == "missing":
        out.append(
            "**No root license.** GitHub reports no license, so the default is all rights reserved: "
            "the code cannot be reused and a maintainer cannot cleanly accept your patch. A license "
            "file is a prerequisite, not a nicety."
        )
    elif state == "unknown":
        label = row.get("License") or "Other"
        out.append(
            f"**License file present but unclassified** (GitHub reports {label}). "
            "A file exists but its terms could not be identified, so reuse is neither clearly permitted "
            "nor clearly forbidden — read it before touching the code."
        )
    else:
        label = row.get("License") or "unnamed"
        out.append(
            f"**License present** ({label}) — reuse is permitted under those terms, so the "
            "gap is procedural rather than legal."
        )
    out.append(
        "**Issue tracker open**, which is why this is `silent` and not `closed`: there is a channel, "
        "just no published process behind it."
    )
    if days is not None:
        # "1 days" reads as carelessness in a document whose whole point is precision
        unit = "day" if round(days) == 1 else "days"
        if days < 30:
            out.append(f"**Very active** ({days:.0f} {unit} since last push) — an issue filed now will be seen.")
        elif days < 365:
            out.append(f"**Active** ({days:.0f} {unit} since last push).")
        else:
            out.append(f"**Quiet** ({days:.0f} {unit} since last push) — expect a slow answer, if any.")
    if not (row.get("Description") or "").strip():
        out.append("**No description**, so an outsider cannot tell from the listing what the project is for.")
    return out


def draft(row: dict, bucket: str) -> str | None:
    full = row["FullName"]
    stars = row.get("Stars") or "0"
    lang = row.get("Language") or "unknown"

    if bucket.startswith("no-license"):
        return f"""Title: No repository-level LICENSE file

`{full}` has no LICENSE at its root, so GitHub reports no license and reuse
defaults to all rights reserved. Anyone reading or forking the {lang} code cannot
tell what they are allowed to do with it.

Could a root LICENSE be added (Apache-2.0, MIT, or NOSA 1.3 as appropriate), or —
if the release is covered by an SRA — could the terms be stated in the README?

This also gates contributions: without a license, a pull request cannot be
accepted cleanly."""

    if bucket.startswith("licensed"):
        return f"""Title: Would you accept a short CONTRIBUTING.md?

`{full}` is licensed ({row.get('License')}) and the issue tracker is open, but there is no
CONTRIBUTING.md or CODE_OF_CONDUCT.md, so it is not obvious whether outside pull
requests are welcome or what a review looks like.

I can draft a short CONTRIBUTING.md (fork, branch, PR, what you look for in a
review) and, if useful, a CODE_OF_CONDUCT.md, and send it as a PR so you can
accept, edit or decline.

If the answer is "no external contributions", a single line in the README saying
so would be just as useful — it saves people the guesswork. ({stars} stars, {lang}.)"""

    return None


def render(row: dict, cache_entry: dict | None) -> tuple[str, str]:
    days = age_days(row)
    bucket, action, file_issue = diagnose(row, days)
    full = row["FullName"]

    lines = [
        f"# {full}",
        "",
        f"> Status `silent` · score {row.get('ContributionScore') or '?'}/4 · {row.get('Language') or 'unknown'} · "
        f"{row.get('Stars') or 0} stars · last push {row.get('LastPushed') or 'unknown'}",
        "",
        f"- Repository: {row.get('URL')}",
        f"- License: {row.get('License') or 'Not specified'}",
        f"- Issue tracker: {'open' if row.get('IssuesEnabled') == 'TRUE' else 'disabled'}",
        f"- Guide source: {row.get('GuideSource') or 'none'}",
        # the date the dataset was captured, not the date this file was rebuilt:
        # re-running the generator must not re-date the evidence
        f"- Screened: {(row.get('CapturedOn') or '')[:10] or 'unknown'}",
        "",
        "## Why it is silent",
        "",
        "Four probes ran against the default branch: `CONTRIBUTING.md` (plus `.github/` and `docs/` "
        "variants), `CODE_OF_CONDUCT.md`, `GOVERNANCE.md`, and the GitHub issue flag. None of the "
        "three files exists and the README contains no imperative contribution guidance, while the "
        "issue tracker is open — hence `silent` rather than `closed`.",
        "",
        "## What is particular here",
        "",
    ]
    lines += [f"- {item}" for item in particularity(row, days)]

    lines += ["", "## Recommended action", "", action, ""]

    body = draft(row, bucket) if file_issue else None
    if body:
        lines += ["## Draft issue", "", "```text", body, "```", ""]
    else:
        lines += ["## Draft issue", "", "None. See the recommendation above.", ""]

    lines += [
        "## What was not checked",
        "",
        "- The git tree (so a license living in a subdirectory is invisible here),",
        "- the pull-request history (whether outside contributors are actually merged),",
        "- the funding line (whether SPD-41a binds this repository at all).",
        "",
        "Treat this as a screening document. Confirm those three points before filing.",
        "",
    ]

    if cache_entry and cache_entry.get("readme_evidence"):
        lines += ["> README evidence captured during the scan: "
                  f"\"{cache_entry['readme_evidence'][:200]}\"", ""]

    return bucket, "\n".join(lines)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--csv", default="db/nasa_github_repositories_enriched.csv")
    ap.add_argument("--cache", default="db/contribution_cache.json")
    ap.add_argument("--out", default="docs/issues/silent")
    args = ap.parse_args()

    rows = [r for r in csv.DictReader(Path(args.csv).open(encoding="utf-8-sig"))
            if r["ContributionStatus"] == "silent"]
    cache = json.loads(Path(args.cache).read_text(encoding="utf-8")) if Path(args.cache).exists() else {}

    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    for stale in out.glob("*.md"):
        stale.unlink()

    buckets: dict[str, int] = {}
    index_rows = []
    for row in rows:
        bucket, body = render(row, cache.get(row["FullName"]))
        path = out / f"{slug(row['FullName'])}.md"
        path.write_text(body, encoding="utf-8")
        buckets[bucket] = buckets.get(bucket, 0) + 1
        days = age_days(row)
        index_rows.append({
            "full": row["FullName"],
            "name": row["RepoName"],
            "lang": row.get("Language") or "",
            "stars": int(row.get("Stars") or 0),
            "license": row.get("License") or "Not specified",
            "days": days if days is not None else 9999,
            "bucket": bucket,
            "file": path.name,
        })

    order = ["no-license-active", "licensed-active", "no-license-dormant",
             "licensed-dormant", "abandoned", "unknown"]
    actionable = [r for r in index_rows if r["bucket"] in ("no-license-active", "licensed-active")]
    actionable.sort(key=lambda r: (-r["stars"], r["days"]))

    index = [
        "# Silent repositories — screening dossiers",
        "",
        f"> {len(rows)} repositories classified `silent` on the 2026-11-29 scan. One file each, named "
        "`owner__repo.md`.",
        "",
        "## What a dossier is",
        "",
        "A screening document, not a verdict. Each one states why the repository is `silent`, what is "
        "particular about it, whether an issue is worth filing, and — when it is — a draft ready to "
        "paste. Three things were **not** inspected per repository: the git tree, the pull-request "
        "history, and the funding line. Confirm those before filing.",
        "",
        "## Distribution",
        "",
        "| Bucket | Repositories | Meaning |",
        "| --- | --- | --- |",
        f"| `no-license-active` | {buckets.get('no-license-active', 0)} | Active, no license, tracker open — **license issue first** |",
        f"| `licensed-active` | {buckets.get('licensed-active', 0)} | Active and licensed — **offer a CONTRIBUTING.md** |",
        f"| `no-license-dormant` | {buckets.get('no-license-dormant', 0)} | No license, 1–2 years quiet — file only if you will use it |",
        f"| `licensed-dormant` | {buckets.get('licensed-dormant', 0)} | Licensed, 1–2 years quiet — low priority |",
        f"| `abandoned` | {buckets.get('abandoned', 0)} | Over two years quiet — **do not file** |",
        f"| `unknown` | {buckets.get('unknown', 0)} | Missing activity date |",
        "",
        "## Do not file in bulk",
        "",
        "Filing the same request across hundreds of trackers is spam and will cost you the goodwill of "
        "the teams that do answer. The aggregate belongs in one email to `HQ-SMD-SPD41@mail.nasa.gov`; "
        "individual issues belong on repositories you actually intend to use. The list below is sorted "
        "to help you pick a handful, not to be worked through.",
        "",
        f"## The {len(actionable)} actionable candidates, by stars",
        "",
        "| Repository | Language | Stars | License | Quiet for | Bucket | Dossier |",
        "| --- | --- | --- | --- | --- | --- | --- |",
    ]
    for r in actionable[:60]:
        index.append(
            f"| [{r['full']}](https://github.com/{r['full']}) | {r['lang']} | {r['stars']} | "
            f"{r['license']} | {r['days']:.0f} d | `{r['bucket']}` | [{r['file']}]({r['file']}) |"
        )

    # Every dossier has to be reachable from this file: an index that stops at the
    # top 60 leaves 411 pages that only a directory listing can find.
    index += ["", f"## All {len(rows)} dossiers, A\u2013Z", "",
              "Grouped by bucket, alphabetical inside each. Every file in this directory is listed once, "
              "so none is reachable only by listing the folder.", ""]
    for key in order:
        group = sorted((r for r in index_rows if r["bucket"] == key), key=lambda r: r["full"].lower())
        if not group:
            continue
        index += [f"### `{key}` \u2014 {len(group)}", ""]
        for r in group:
            index.append(f"- [{r['full']}]({r['file']}) \u00b7 {r['lang']} \u00b7 {r['days']:.0f} d")
        index.append("")

    (out / "README.md").write_text("\n".join(index), encoding="utf-8")

    print(f"dossiers written: {len(rows)} -> {out}")
    for key in order:
        if key in buckets:
            print(f"  {key:<20} {buckets[key]}")
    print(f"actionable: {len(actionable)} | index rows shown: {min(60, len(actionable))}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
