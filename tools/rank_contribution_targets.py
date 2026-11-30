"""Rank the recently-active NASA repositories by the probability that an outside
contribution gets reviewed, and explain each score.

The score is a documented heuristic, not a measurement. It answers one question:
"if I open a pull request here next week, how likely is a maintainer to engage?"
Every component is derived from a field in the captured dataset, so each score can
be reconstructed and argued with.

Usage:  python tools/rank_contribution_targets.py
Reads:  db/nasa_github_repositories_enriched.csv
        db/target_evidence.json   (optional, page-level verification of the top N)
Writes: docs/contribution-targets.md
        db/contribution_targets.csv
"""

from __future__ import annotations

import csv
import json
from dataclasses import dataclass, field
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CSV_IN = ROOT / "db" / "nasa_github_repositories_enriched.csv"
EVIDENCE = ROOT / "db" / "target_evidence.json"
MD_OUT = ROOT / "docs" / "contribution-targets.md"
CSV_OUT = ROOT / "db" / "contribution_targets.csv"

WINDOW_DAYS = 122  # four months, 30.44 days per month

UNIT_DAYS = {
    "minutes": 1 / 1440,
    "hours": 1 / 24,
    "days": 1,
    "weeks": 7,
    "months": 30.44,
    "years": 365.25,
}

# --- the model ---------------------------------------------------------------
# Each band is a judgement call. The comments say what the band is trying to
# capture, because the numbers alone would look arbitrary.
PROCESS = {  # is there a stated route for outside work?
    "open": (30, "contribution guide + code of conduct + open tracker"),
    "documented": (24, "contribution guide + open tracker, no code of conduct"),
    "gated": (12, "guide exists but the tracker is closed - contact is indirect"),
    "silent": (6, "open tracker but no stated contribution process"),
    "closed": (0, "no guide and the tracker is closed"),
}

LICENSE = {  # can your contribution legally land?
    "Apache License 2.0": (22, "Apache-2.0"),
    "MIT License": (22, "MIT"),
    "BSD 3-Clause \"New\" or \"Revised\" License": (18, "BSD-3-Clause"),
    "BSD 2-Clause \"Simplified\" License": (18, "BSD-2-Clause"),
    "GNU General Public License v3.0": (14, "GPL-3.0 (copyleft; some employers block it)"),
    "GNU General Public License v2.0": (14, "GPL-2.0 (copyleft; some employers block it)"),
    "Mozilla Public License 2.0": (14, "MPL-2.0"),
    "Other": (5, "GitHub 'Other' - unclassified, needs manual reading"),
    "Not specified": (0, "no licence - contribution is legally ambiguous"),
}


def activity_band(days: int) -> tuple[int, str]:
    if days <= 14:
        return 22, f"pushed {days}d ago"
    if days <= 30:
        return 18, f"pushed {days}d ago"
    if days <= 60:
        return 14, f"pushed {days}d ago"
    if days <= 90:
        return 9, f"pushed {days}d ago"
    return 5, f"pushed {days}d ago (edge of the window)"


def fit_band(stars: int) -> tuple[int, str]:
    """Project size, from the point of view of one outside PR.

    Too large and you compete with a paid team and a backlog; too small and there
    may be nobody left to review. The middle is where a single PR is visible.
    """
    if 20 <= stars < 500:
        return 16, f"{stars} stars - one PR is visible to the maintainers"
    if 500 <= stars < 2000:
        return 11, f"{stars} stars - mid-size, review queue is longer"
    if stars >= 2000:
        return 6, f"{stars} stars - large project, PR competes with a backlog"
    if 5 <= stars < 20:
        return 13, f"{stars} stars - very small, audience may be thin"
    return 7, f"{stars} stars - minimal traction"


@dataclass
class Candidate:
    full_name: str
    language: str
    license: str
    status: str
    guide_source: str
    stars: int
    forks: int
    days: int
    url: str
    description: str
    last_pushed: str
    score: int = 0
    tier: str = ""
    reasons: list[str] = field(default_factory=list)
    evidence: dict | None = None

    @property
    def repo_name(self) -> str:
        return self.full_name.split("/", 1)[1]


def age_days(age_value: str, age_unit: str) -> int:
    try:
        return int(round(float(age_value) * UNIT_DAYS.get(age_unit, 1)))
    except (TypeError, ValueError):
        return 10**6


def score(c: Candidate) -> None:
    proc, proc_text = PROCESS.get(c.status, (0, c.status))
    lic, lic_text = LICENSE.get(c.license, (5, c.license or "unknown"))
    act, act_text = activity_band(c.days)
    fit, fit_text = fit_band(c.stars)
    chan = 10 if c.status in {"open", "documented", "silent"} else 0

    c.score = proc + lic + act + fit + chan
    c.reasons = [proc_text, lic_text, act_text, fit_text]
    if chan:
        c.reasons.append("issue tracker open")
    else:
        c.reasons.append("issue tracker closed - no public discussion channel")

    if c.score >= 80:
        c.tier = "A"
    elif c.score >= 66:
        c.tier = "B"
    elif c.score >= 50:
        c.tier = "C"
    else:
        c.tier = "D"


def load_candidates() -> list[Candidate]:
    with CSV_IN.open(encoding="utf-8-sig") as fh:
        rows = list(csv.DictReader(fh))

    out: list[Candidate] = []
    for r in rows:
        days = age_days(r["AgeValue"], r["AgeUnit"])
        if days > WINDOW_DAYS:
            continue
        out.append(
            Candidate(
                full_name=r["FullName"],
                language=r["Language"] or "unknown",
                license=r["License"] or "Not specified",
                status=(r["ContributionStatus"] or "unscanned").lower(),
                guide_source=r["GuideSource"] or "none",
                stars=int(float(r["Stars"] or 0)),
                forks=int(float(r["Forks"] or 0)),
                days=days,
                url=r["URL"],
                description=(r["Description"] or "").strip(),
                last_pushed=r["LastPushed"],
            )
        )
    for c in out:
        score(c)
    # Sort by score, then by activity: a fresher project at the same score is the
    # better bet. Stars break the remaining ties downward (smaller first).
    out.sort(key=lambda c: (-c.score, c.days, c.stars))
    return out


def load_evidence() -> dict[str, dict]:
    if not EVIDENCE.exists():
        return {}
    data = json.loads(EVIDENCE.read_text(encoding="utf-8"))
    return {item["full_name"]: item for item in data.get("verified", [])}


def tier_counts(cands: list[Candidate]) -> dict[str, int]:
    counts = {"A": 0, "B": 0, "C": 0, "D": 0}
    for c in cands:
        counts[c.tier] += 1
    return counts


def status_counts(cands: list[Candidate]) -> dict[str, int]:
    counts: dict[str, int] = {}
    for c in cands:
        counts[c.status] = counts.get(c.status, 0) + 1
    return dict(sorted(counts.items(), key=lambda kv: -kv[1]))


def table_row(c: Candidate, index: int, evidence: dict[str, dict]) -> str:
    ev = evidence.get(c.full_name)
    mark = ""
    if ev:
        mark = " ✔"
    elif index <= 20:
        mark = ""
    lic = "none" if c.license == "Not specified" else c.license.replace(" License", "")
    return (
        f"| {index} | [{c.full_name}]({c.url}){mark} | {c.tier} | **{c.score}** | "
        f"{c.status} | {lic} | {c.days} d | {c.stars} | {c.language} |"
    )


def evidence_block(c: Candidate, ev: dict) -> str:
    """Page-level facts collected by hand for the top of the list."""
    lines = [f"### {ev.get('measured_rank', '?')}. {c.full_name} - {ev.get('verdict', '')}", ""]
    lines.append(
        f"Prior score **{c.score}** (tier {c.tier}, rank {ev.get('prior_rank', '?')}) · "
        f"{c.status} · {c.license} · pushed {c.days} d before the capture · {c.stars} ★"
    )
    if c.description:
        lines += ["", f"> {c.description}"]
    lines.append("")
    lines.append("| Open issues | Open PRs | Merged, 90 d | Distinct authors | Dispatch |")
    lines.append("| --- | --- | --- | --- | --- |")
    lines.append(
        f"| {ev.get('open_issues', '-')} | {ev.get('open_prs', '-')} | "
        f"{ev.get('merged_prs_90d', '-')} | {ev.get('distinct_authors', '-')} | "
        f"{ev.get('dispatch', '-')} |"
    )
    lines.append("")
    lines.append(f"**Prior said:** {c.score} - {'; '.join(c.reasons)}.")
    if ev.get("contributing"):
        lines.append("")
        lines.append(f"**Contribution guide:** {ev['contributing']}")
    if ev.get("reading"):
        lines += ["", f"**Why this probability:** {ev['reading']}"]
    if ev.get("first_issue"):
        lines += ["", f"**Where to start:** {ev['first_issue']}"]
    lines.append("")
    return "\n".join(lines)


def main() -> int:
    cands = load_candidates()
    evidence = load_evidence()
    for c in cands:
        if c.full_name in evidence:
            c.evidence = evidence[c.full_name]

    tiers = tier_counts(cands)
    statuses = status_counts(cands)
    captured = next((c.last_pushed for c in cands), "")

    with CSV_OUT.open("w", newline="", encoding="utf-8") as fh:
        writer = csv.writer(fh)
        writer.writerow(
            ["rank", "full_name", "tier", "score", "status", "license", "days",
             "stars", "forks", "language", "guide_source", "url", "verified"]
        )
        for i, c in enumerate(cands, 1):
            writer.writerow(
                [i, c.full_name, c.tier, c.score, c.status, c.license, c.days,
                 c.stars, c.forks, c.language, c.guide_source, c.url,
                 "yes" if c.full_name in evidence else "no"]
            )

    lines: list[str] = []
    lines += [
        "# Contribution targets — the recently active repositories, ranked",
        "",
        "Companion to [the silent-repository dossiers](issues/silent/README.md) and the",
        "[contribution ledger](contributions.md). Those answer *who publishes a process*.",
        "This one answers a different and more practical question:",
        "",
        "> Of the 209 repositories with a push in the last four months, where is an",
        "> outside pull request most likely to be reviewed and merged?",
        "",
        "Rendered as a single page carrying all 209 rows: [`contribution-targets.html`](contribution-targets.html).",
        "This report as a document: [`contribution-targets-report.html`](contribution-targets-report.html).",
        "",
        f"Window: **{WINDOW_DAYS} days** before the capture, {captured or 'unknown'}. "
        f"Candidates: **{len(cands)}** of 636.",
        "",
        "## The ranking is a prior, not a measurement",
        "",
        "Nobody can compute the probability that a maintainer answers a stranger. What",
        "follows is a documented heuristic built from the captured fields, with the",
        "weights written down so the order can be argued with rather than trusted.",
        "",
        "| Component | Max | What it is trying to capture |",
        "| --- | --- | --- |",
        "| **Process** | 30 | Is there a stated route for outside work? guide + conduct + tracker 30, guide + tracker 24, guide but tracker closed 12, tracker only 6, neither 0. |",
        "| **Licence** | 22 | Can the contribution legally land? Apache/MIT 22, BSD 18, copyleft 14, GitHub \"Other\" 5, none 0. |",
        "| **Activity** | 22 | Is the project alive? ≤14 d 22, ≤30 d 18, ≤60 d 14, ≤90 d 9, else 5. |",
        "| **Fit** | 16 | Is one PR visible? 20–499 ★ 16, 5–19 ★ 13, 500–1999 ★ 11, <5 ★ 7, ≥2000 ★ 6. |",
        "| **Channel** | 10 | Is there an open issue tracker to discuss in first? |",
        "",
        "Tiers: **A** ≥ 80, **B** 66–79, **C** 50–65, **D** < 50.",
        "",
        "**What the score cannot see.** Whether a maintainer actually replies. Whether",
        "the last ten outside PRs were merged or ignored. Whether the guide is current or",
        "a 2019 template. Those are page-level facts, so they were checked by hand for the",
        "top of the list — those rows are marked ✔ and get a full reading; every other row",
        "is screening data only and its position is a prior, not a finding.",
        "",
        "## Shape of the result",
        "",
        f"- **{len(cands)}** repositories inside the four-month window.",
        f"- Tier A: **{tiers['A']}** · B: **{tiers['B']}** · C: **{tiers['C']}** · D: **{tiers['D']}**.",
        "- By contribution status: "
        + ", ".join(f"{k} {v}" for k, v in statuses.items())
        + ".",
        "",
    ]

    # --- the verified cohort ---------------------------------------------------
    prior_rank = {c.full_name: i for i, c in enumerate(cands, 1)}
    verified = [c for c in cands if c.full_name in evidence]
    verified.sort(key=lambda c: evidence[c.full_name].get("measured_rank", 999))
    for c in verified:
        evidence[c.full_name]["prior_rank"] = prior_rank[c.full_name]

    if verified:
        lines += [
            "## The measured cohort — 15 repositories read page by page",
            "",
            "For these, the prior was replaced by observation. Four numbers come from the",
            "GitHub API on the capture date: open issues, open PRs, PRs merged in the",
            "preceding 90 days, and how many distinct people those merges belong to.",
            "",
            "**Dispatch** is `merged / (merged + open)` — the share of incoming work that",
            "actually lands. It is the single most predictive number here: it separates",
            "projects that are reviewed from projects that merely accept pull requests.",
            "",
            "| Measured # | Repository | Verdict | Merged 90 d | Open PRs | Dispatch | Open issues | Authors | Prior rank |",
            "| --- | --- | --- | --- | --- | --- | --- | --- | --- |",
        ]
        for c in verified:
            ev = evidence[c.full_name]
            lines.append(
                f"| {ev.get('measured_rank')} | [{c.full_name}]({c.url}) | {ev.get('verdict')} | "
                f"{ev.get('merged_prs_90d')} | {ev.get('open_prs')} | {ev.get('dispatch')} | "
                f"{ev.get('open_issues')} | {ev.get('distinct_authors')} | {ev['prior_rank']} |"
            )
        lines += [
            "",
            "> Small samples are labelled as such in the readings. A dispatch of 1.00 built on",
            "> three merges and no open PRs is not evidence of responsiveness; it is an absence",
            "> of data.",
            "",
        ]
        for c in verified:
            lines.append(evidence_block(c, evidence[c.full_name]))

        # --- where the model was wrong ---------------------------------------
        movers = sorted(
            verified,
            key=lambda c: evidence[c.full_name]["prior_rank"] - evidence[c.full_name].get("measured_rank", 999),
        )
        lines += [
            "## Where the prior was wrong",
            "",
            "The gap between the two orders is the useful part of this document. Every one",
            "of these was invisible to the dataset and visible on the page.",
            "",
            "| Repository | Prior rank | Measured rank | What the data could not see |",
            "| --- | --- | --- | --- |",
        ]
        for c in movers:
            ev = evidence[c.full_name]
            delta = ev["prior_rank"] - ev.get("measured_rank", 999)
            if abs(delta) < 3:
                continue
            # delta < 0 means the prior ranked it higher than the page does.
            direction = "overrated by the prior" if delta < 0 else "underrated by the prior"
            note = {
                "nasa/terra-ui-components": "42 merges in 90 days — the busiest reviewer in the cohort sat at #16 because it is a small repository with 11 stars, and the fit component reads small as low-signal.",
                "nasa/LPDAAC-Data-Resources": "Scored 100 on process and pushed two days ago, but the tracker has zero issues: the highest score in the dataset belongs to a repository with no conversation to join.",
                "nasa/openmct": "13,234 stars and a complete guide, yet 60 open PRs against 10 merges — capacity collapses at this scale and no field in the dataset records it.",
                "nasa/bingo": "The only repository here with guide, conduct *and* governance, and one merged PR per quarter: process is not capacity.",
                "nasa/gesdisc-meditor": "20 open issues against 2 merges in 90 days — issues accumulate faster than they close, so a new issue is a long wait.",
                "nasa/spacewasm": "1,637 stars but 47 merges and 10 authors: large did not mean slow here, which is why the fit penalty is a weak component.",
                "nasa/VITALS": "A dispatch ratio of 1.00 on three merges — arithmetic that looks like excellence and means nothing.",
                "nasa/GEDI-Data-Resources": "Scored 100 like its sibling: 'open' is a documentary fact about a guide and a tracker flag, not an activity measure. One merge per quarter from one account.",
                "nasa/mmt": "Prior put it fifth on recency and licence; the page shows 18 open PRs against 16 merges, so the queue never shrinks. Recency of the default branch hides review latency.",
                "nasa/fpp": "Six places better than the prior: 45 merges against 3 open PRs is the best dispatch in the cohort, and only the page could show it.",
                "nasa/cFE": "Thirteen places better on throughput (34 merges) — but 41 open PRs is the backlog the prior's fit penalty was reaching for, arrived at by accident rather than by measurement.",
                "nasa/fprime": "Prior penalised 11,905 stars as 'a large project with a backlog'; measured, it merges 48 PRs a quarter from 19 people. It is large and staffed, which the star count cannot distinguish.",
            }.get(c.full_name, f"{direction}: the two orders differ by {abs(delta)} places, and the reading above explains which one to believe.")
            lines.append(
                f"| [{c.full_name}]({c.url}) | {ev['prior_rank']} | {ev.get('measured_rank')} | {note} |"
            )
        lines.append("")

    # --- top of the unverified ranking ----------------------------------------
    lines += [
        "## Top 40 by score",
        "",
        "✔ = page-level verification, see above. Everything else is the model talking.",
        "",
        "| # | Repository | Tier | Score | Status | Licence | Last push | ★ | Language |",
        "| --- | --- | --- | --- | --- | --- | --- | --- | --- |",
    ]
    for i, c in enumerate(cands[:40], 1):
        lines.append(table_row(c, i, evidence))
    lines.append("")

    # --- by tier ---------------------------------------------------------------
    for tier, label in (
        ("A", "Tier A — best odds: process published, licence clear, recently pushed, right size"),
        ("B", "Tier B — good odds, one defect (no conduct policy, larger project, or slower cadence)"),
        ("C", "Tier C — workable but expect friction"),
        ("D", "Tier D — not worth a first contribution"),
    ):
        group = [c for c in cands if c.tier == tier]
        lines += [f"## {label}", ""]
        if not group:
            lines += ["_None._", ""]
            continue
        lines += [
            f"{len(group)} repositories.",
            "",
            "| # | Repository | Tier | Score | Status | Licence | Last push | ★ | Language |",
            "| --- | --- | --- | --- | --- | --- | --- | --- | --- |",
        ]
        for i, c in enumerate(group, 1):
            lines.append(table_row(c, i, evidence))
        lines.append("")

    # --- explicit non-targets --------------------------------------------------
    silent = [c for c in cands if c.status in {"silent", "closed", "gated"}]
    lines += [
        "## Active but not recommended",
        "",
        f"**{len(silent)}** of the {len(cands)} active repositories are active without a usable",
        "contribution route — `silent` (tracker open, no guide), `gated` (guide, tracker",
        "closed) or `closed` (neither). Pushing a PR into one of these is not forbidden, it",
        "is simply unplanned for: nothing states what the maintainers expect, and no issue",
        "thread exists to ask. If one of them is a tool you actually depend on, the",
        "productive move is an issue offering to write the `CONTRIBUTING.md`, not an",
        "unannounced pull request. Per-repository detail is in",
        "[`issues/silent/`](issues/silent/README.md).",
        "",
        "| Repository | Status | Score | Last push | ★ |",
        "| --- | --- | --- | --- | --- |",
    ]
    for c in silent[:25]:
        lines.append(
            f"| [{c.full_name}]({c.url}) | {c.status} | {c.score} | {c.days} d | {c.stars} |"
        )
    lines += ["", f"_…and {max(0, len(silent) - 25)} more in `db/contribution_targets.csv`._", ""]

    # --- method notes ----------------------------------------------------------
    lines += [
        "## How to use this",
        "",
        "1. Take the top three of tier A. Read the issue tracker, not the README — the",
        "   tracker is where the maintainers' current expectations live.",
        "2. Pick an issue that is already open and specific. Do not invent work: on a small",
        "   project the maintainer has usually done the triage, and an issue with a clear",
        "   scope is an invitation.",
        "3. Comment with your intended approach before writing code. On `nasa/ncompare`,",
        "   issue #363 sat open for three months for want of a volunteer.",
        "4. Run the existing test suite on a clean checkout first. If it is red, that is",
        "   information, and often the most useful issue you can file.",
        "",
        "## Limits, stated plainly",
        "",
        "- The weights are judgement, not regression. They were chosen to encode the",
        "  reasoning in `§7.5.1` of [`../AI_CONTEXT.md`](../AI_CONTEXT.md) and are open to",
        "  revision.",
        "- Reputation, response latency and review tone are invisible here. A tier A row",
        "  can still be a project whose maintainer is on leave.",
        "- Stars are a poor proxy for maintainer capacity; they were used only to keep the",
        "  fit band honest, and that is the weakest component in the model.",
        "- Regenerate with `python tools/rank_contribution_targets.py` after any new scan.",
        "",
    ]

    MD_OUT.write_text("\n".join(lines), encoding="utf-8")
    print(f"candidates : {len(cands)}")
    print("tiers      : " + " · ".join(f"{k} {v}" for k, v in tiers.items()))
    print("verified   : " + (", ".join(verified_names) if (verified_names := [c.full_name for c in verified]) else "none"))
    print(f"wrote      : {MD_OUT.relative_to(ROOT)}")
    print(f"wrote      : {CSV_OUT.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
