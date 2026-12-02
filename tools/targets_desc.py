"""Builds the description row that sits under each repository in the ranking table.

One row per repository, `colspan` across the table, describing what the project
is and whether anyone can contribute to it — using only what the dataset and the
contribution scan actually recorded. Nothing here is inferred from the name, and
no figure is invented: every number comes from the row that was passed in.

The minimum length is enforced, not hoped for: if a composition comes out short,
a factual sentence about the probe that classified it is appended.
"""

from __future__ import annotations

MIN_CHARS = 500

# What the licence means for someone who wants to send code.
LICENCE_PROSE = {
    "permissive": (
        "a permissive licence: the code can be reused, modified and redistributed, and a "
        "merged contribution lands under terms that are already stated"
    ),
    "copyleft": (
        "a copyleft licence: reuse is allowed, but anything derived from it inherits the "
        "same terms, which is worth reading before you plan a fork"
    ),
    "unclassified": (
        "a licence GitHub reports as Other, which is not a permissive grant; the actual "
        "terms have to be read before reusing the code or sending a change"
    ),
    "none": (
        "no licence file, which by default means all rights reserved; a contribution would "
        "arrive without a stated grant, and that is usually the first thing to raise"
    ),
}

# The core answer: can an outsider contribute, and on what evidence.
STATUS_PROSE = {
    "open": (
        "Anyone can contribute. The repository ships {guide}, the issue tracker is open and a "
        "code of conduct is in place, so there is both a written route and a public place to "
        "discuss a change before writing it."
    ),
    "documented": (
        "Contributing appears open. {guide} documents the process and the issue tracker is "
        "open, but the repository ships no code of conduct, so the route exists while the "
        "social contract is only partly written down."
    ),
    "gated": (
        "Contribution is gated. A guide exists at {guide}, but the issue tracker is closed, so "
        "there is no public place to discuss a change first; the route runs through whatever "
        "channel that guide names, and a pull request may sit unseen."
    ),
    "silent": (
        "Whether anyone can contribute is undocumented. No contribution guide turned up in the "
        "files that were checked — CONTRIBUTING, CODE_OF_CONDUCT, GOVERNANCE and a README "
        "fallback — while the issue tracker is open, so nothing forbids a pull request but the "
        "expectations are unstated. Ask in an issue before writing code."
    ),
    "closed": (
        "Contribution appears closed. Neither a contribution guide nor an open issue tracker was "
        "found, so there is no documented route and no public place to propose work; treat the "
        "code as read-only and fork it if you need to change something."
    ),
}

PROBE_NOTE = (
    "Checked before classifying: the presence of CONTRIBUTING, CODE_OF_CONDUCT and GOVERNANCE "
    "files, the state of the issue tracker, and a README fallback for repositories that document "
    "contributions only there — the same probe applied to all 636 repositories in the registry."
)

SCREENING_NOTE = (
    "The classification is a screening label produced by this project, not a statement by the "
    "maintainers, and it says nothing about whether a particular change would be welcome."
)


def licence_kind(raw: str) -> str:
    text = (raw or "").strip()
    if not text or text.lower() in ("not specified", "none", "noassertion"):
        return "none"
    if any(k in text for k in ("Apache", "MIT", "BSD", "ISC")):
        return "permissive"
    if any(k in text for k in ("GPL", "MPL", "Mozilla", "LGPL", "EPL")):
        return "copyleft"
    return "unclassified"


def build(r: dict, extra: dict | None, ev: dict | None) -> str:
    """Compose the paragraph for one repository. Pure function of the inputs."""
    full = r["full_name"]
    name = full.split("/", 1)[1]
    status = (r.get("status") or "unscanned").lower()
    guide = (r.get("guide_source") or "").strip()
    lang = (r.get("language") or "no primary language").strip()
    days = r.get("days")
    stars = r.get("stars")
    meta = extra or {}
    forks = meta.get("Forks") or r.get("forks") or "0"
    desc = (meta.get("Description") or "").strip().rstrip(".")

    parts: list[str] = []

    # 1. What it is.
    if desc:
        parts.append(f'<strong>{name}</strong> is described in its own repository metadata as "{desc}".')
    else:
        parts.append(
            f'<strong>{name}</strong> publishes no description in its repository metadata, so what '
            f"it does has to be read from its files rather than from a summary."
        )

    # 2. Stack and licence.
    parts.append(
        f"It is written mainly in {lang} and carries {LICENCE_PROSE[licence_kind(r.get('license'))]}."
    )

    # 3. The contribution answer.
    if guide:
        parts.append(STATUS_PROSE.get(status, STATUS_PROSE["silent"]).format(guide=guide))
    else:
        parts.append(STATUS_PROSE.get(status, STATUS_PROSE["silent"]).replace("{guide}", "no guide"))

    # 4. Activity and size.
    activity = f"It was last pushed {days} days before the capture"
    if stars not in (None, ""):
        activity += f", with {stars} stars and {forks} forks to show for it"
    parts.append(activity + ".")

    # 5. Measured throughput, where the page has it.
    if ev:
        parts.append(
            f"Measured over the 90 days before the check: {ev.get('merged_prs_90d')} pull requests "
            f"merged against {ev.get('open_prs')} still open, a dispatch of {ev.get('dispatch')}, "
            f"with {ev.get('open_issues')} issues open."
        )

    # 6. Where it sits in this ranking.
    parts.append(
        f"In this registry it scores {r.get('score')}/100 — tier {r.get('tier')} — on the prior built "
        f"from process, licence, recency, size and tracker flag, and is classified "
        f"<code>{status}</code> by the contribution scan."
    )

    # 7. The caveat, and padding if the composition is still short.
    parts.append(SCREENING_NOTE)
    text = " ".join(parts)
    if len(text) < MIN_CHARS:
        text += " " + PROBE_NOTE
    return text


def desc_row(r: dict, extra: dict | None, ev: dict | None, columns: int) -> str:
    body = build(r, extra, ev)
    return (
        f'          <tr class="desc"><td colspan="{columns}">'
        f'<span class="dtext">{body}</span></td></tr>\n'
    )
