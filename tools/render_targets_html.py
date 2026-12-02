"""Render docs/contribution-targets.html from the ranked dataset.

The page is generated, never hand-edited: rewrite the prose constants here,
run the script, and the HTML is rebuilt. Data comes from
db/contribution_targets.csv (the ranking) and db/target_evidence.json
(the measured cohort and its readings).

Usage:  python tools/render_targets_html.py
Writes: docs/contribution-targets.html
"""

from __future__ import annotations

import csv
import html
import json

from targets_desc import desc_row
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CSV_IN = ROOT / "db" / "contribution_targets.csv"
EVIDENCE = ROOT / "db" / "target_evidence.json"
ENRICHED = ROOT / "db" / "nasa_github_repositories_enriched.csv"
HTML_OUT = ROOT / "docs" / "contribution-targets.html"

LICENSE_LABEL = {
    "Apache License 2.0": "Apache-2.0",
    "MIT License": "MIT",
    "BSD 3-Clause \"New\" or \"Revised\" License": "BSD-3",
    "BSD 2-Clause \"Simplified\" License": "BSD-2",
    "GNU General Public License v3.0": "GPL-3.0",
    "GNU General Public License v2.0": "GPL-2.0",
    "Mozilla Public License 2.0": "MPL-2.0",
    "Other": "Other",
    "Not specified": "none",
}

CSS = """
  :root{
    --bg:#fafbfc; --panel:#fff; --line:#e0e0e0; --line-soft:#eef1f4; --text:#23272f;
    --muted:#5f6b7a; --blue:#1565c0; --blue-dark:#0d47a1; --green:#2e7d32;
    --purple:#7b1fa2; --orange:#ef6c00; --note-bg:#e3f2fd; --note-line:#1976d2;
    --chip-a:#e6f4ea; --chip-a-fg:#1b5e20; --chip-b:#e3f0fd; --chip-b-fg:#0d47a1;
    --chip-c:#fff4e0; --chip-c-fg:#8c4a00; --chip-d:#eef1f4; --chip-d-fg:#55606d;
  }
  *{box-sizing:border-box}
  html,body{margin:0;padding:0}
  body{
    background:var(--bg);color:var(--text);
    font-family:'Segoe UI',Arial,sans-serif;font-size:15.5px;line-height:1.58;
  }
  /* the page gutter is the point of this revision: 6px, not 22px */
  .page{max-width:none;margin:0;padding:6px}
  .prose{max-width:1500px;margin:0}
  header.top{padding:10px 2px 12px;border-bottom:1px solid var(--line);margin-bottom:10px}
  .eyebrow{
    font-size:11px;letter-spacing:.12em;text-transform:uppercase;
    color:var(--muted);font-weight:700;margin:0 0 4px;
  }
  h1{color:var(--blue);font-size:clamp(24px,2.6vw,31px);line-height:1.15;letter-spacing:-.01em;margin:0 0 6px}
  .meta{margin:0;color:var(--muted);font-size:13px}
  .meta a{color:var(--blue);text-decoration:none;border-bottom:1px solid #cfe0f5}
  main{background:var(--panel);border:1px solid var(--line);border-radius:4px;padding:10px 8px 14px}
  p{margin:0 0 10px}
  h2{color:var(--green);font-size:19px;line-height:1.28;margin:24px 0 8px;padding-bottom:4px;border-bottom:1px solid var(--line-soft)}
  h2:first-of-type{margin-top:10px}
  h3{color:var(--purple);font-size:15px;margin:18px 0 5px}
  a{color:var(--blue)}
  .table-wrap{width:100%;max-width:100%;overflow-x:auto;margin:10px 0 14px;border:1px solid var(--line);border-radius:4px}
  table{width:100%;border-collapse:collapse;font-size:12.5px;background:var(--panel)}
  th{
    padding:5px 7px;background:#f2f5f8;color:var(--blue);font-size:11px;font-weight:700;
    text-align:left;white-space:nowrap;border-bottom:1px solid #d7dde3;
    letter-spacing:.02em;text-transform:uppercase;
  }
  td{padding:4px 7px;border-top:1px solid var(--line-soft);vertical-align:middle}
  tbody tr:nth-child(even){background:#fcfdfe}
  tbody tr:hover{background:#f2f8ff}
  td.num,th.num{font-variant-numeric:tabular-nums;white-space:nowrap;text-align:right}
  .mono{font-family:Consolas,'Courier New',monospace}
  td .repo{font-weight:600;color:#1b2430}
  td.dim{color:var(--muted)}
  /* the 209-row table gets a pinned head, otherwise the columns are lost */
  .table-wrap.fluid{overflow:visible}
  @media (max-width:1150px){.table-wrap.fluid{overflow-x:auto}}
  /* separate borders, so the pinned head is opaque over the rows beneath */
  table.long{border-collapse:separate;border-spacing:0}
  table.long thead th{
    position:sticky;top:0;z-index:3;background:#f2f5f8;
    box-shadow:inset 0 -1px 0 #d7dde3,0 1px 0 #d7dde3;
  }
  .chip{
    display:inline-block;padding:0 6px;border-radius:9px;font-size:10.5px;font-weight:700;
    letter-spacing:.03em;line-height:17px;white-space:nowrap;
  }
  .chip.A{background:var(--chip-a);color:var(--chip-a-fg)}
  .chip.B{background:var(--chip-b);color:var(--chip-b-fg)}
  .chip.C{background:var(--chip-c);color:var(--chip-c-fg)}
  .chip.D{background:var(--chip-d);color:var(--chip-d-fg)}
  .chip.open{background:#e6f4ea;color:#1b5e20}
  .chip.documented{background:#e3f0fd;color:#0d47a1}
  .chip.silent{background:#eef1f4;color:#55606d}
  .chip.gated{background:#fff4e0;color:#8c4a00}
  .chip.closed{background:#fde7e6;color:#a3201b}
  .chip.unscanned{background:#f3f4f6;color:#6b7280}
  .chip.verified{background:#e8f0fe;color:#0b3d91;border:1px solid #c6d9f7}
  /* sortable heads: the affordance has to be visible before the click */
  th.sortable{cursor:pointer;user-select:none}
  th.sortable:hover{background:#e8eef5;color:var(--blue-dark)}
  th.sortable:hover::after{opacity:.95}
  th.sortable::after{
    content:"↕";margin-left:5px;font-size:10px;opacity:.5;font-weight:400;
    display:inline-block;width:8px;
  }
  th.sortable[aria-sort="ascending"]{color:var(--blue-dark)}
  th.sortable[aria-sort="ascending"]::after{content:"▲";opacity:.95}
  th.sortable[aria-sort="descending"]{color:var(--blue-dark)}
  th.sortable[aria-sort="descending"]::after{content:"▼";opacity:.95}
  th.sortable:focus-visible{outline:2px solid var(--blue);outline-offset:-2px}
  .scorebar{margin:8px 0 14px;max-width:100%;overflow-x:auto}
  .scorebar svg{display:block;width:100%;max-width:920px;height:auto}
  blockquote{
    margin:14px 0;padding:10px 14px;border-left:4px solid var(--note-line);
    background:var(--note-bg);border-radius:4px;
  }
  blockquote p:last-child{margin:0}
  .dossier{
    text-decoration:none;margin-left:5px;font-size:12.5px;line-height:1;opacity:.55;
    filter:grayscale(.35);transition:opacity .12s, filter .12s;
  }
  .dossier:hover{opacity:1;filter:none}
  /* description band: a second row per repository, tinted so it reads as
     subordinate to the data row above it rather than as another record */
  tr.desc td{
    background:#f1f6fb;border-top:1px solid #e3ebf4;border-bottom:1px solid #e3ebf4;
    border-left:3px solid #a8c4e0;padding:9px 14px 11px;
    font-size:12.5px;line-height:1.6;color:#39434f;
  }
  tr.desc .dtext{display:block;max-width:110ch}
  tr.desc strong{color:#23272f}
  tr.desc code{
    padding:0 3px;border:1px solid #e6e9ed;border-radius:3px;background:#fff;
    font-family:Consolas,'Courier New',monospace;font-size:.9em;
  }
  tr.desc:hover td{background:#f5f8fb}
  td.mono{white-space:nowrap}
  .sort-help{font-size:12px;color:var(--muted);margin:0 0 8px}
  .sort-help b{color:#2b3a4a}
  code{
    padding:1px 4px;border:1px solid #e6e9ed;border-radius:3px;background:#f3f5f7;
    color:var(--blue-dark);font-family:Consolas,'Courier New',monospace;font-size:.88em;
  }
  ul{margin:0 0 12px;padding-left:20px}
  li{margin:0 0 6px}
  .lead{font-size:16.5px}
  pre{
    margin:12px 0 14px;padding:12px 14px;background:#1e242c;color:#e8eef5;border-radius:5px;
    overflow-x:auto;font-family:Consolas,'Courier New',monospace;font-size:12.5px;line-height:1.5;
  }
  pre code{
    background:transparent;border:0;padding:0;color:inherit;font-size:inherit;
    font-family:inherit;border-radius:0;
  }
  pre .k{color:#7fd1ff}
  details{
    border:1px solid var(--line);border-radius:4px;margin:8px 0;background:#fff;
  }
  details[open]{background:#fcfdfe}
  summary{
    cursor:pointer;padding:7px 10px;font-weight:600;font-size:13.5px;color:#1b2430;
    list-style:none;display:flex;gap:8px;align-items:baseline;flex-wrap:wrap;
  }
  summary::-webkit-details-marker{display:none}
  summary::before{content:"+";color:var(--blue);font-weight:700;width:10px}
  details[open] summary::before{content:"–"}
  summary .verdict{color:var(--muted);font-weight:400;font-size:12px}
  details .body{padding:0 12px 10px 26px;font-size:13.5px}
  details .body p{margin:0 0 8px}
  footer.foot{padding:10px 2px 2px;margin-top:10px;border-top:1px solid var(--line);color:var(--muted);font-size:12px}
  footer.foot a{color:var(--blue);text-decoration:none}
  @media (max-width:640px){
    .page{padding:3px}
    main{padding:10px 9px 14px}
  }
  @media print{
    body{background:#fff}
    .page{padding:0}
    main{border:0;padding:0}
    .table-wrap{overflow:visible}
    pre{background:#f6f8fa;color:#23272f;border:1px solid var(--line)}
    table.long thead th{position:static}
  }
"""

SCORE_SECTION = """
    <h2 id="score">What the Score means</h2>

    <p>
      A higher Score means <strong>more of the conditions for a contribution are documented</strong> —
      nothing more. It is a 0–100 prior over five fields, not a measurement of whether anyone answers.
    </p>

    <div class="scorebar">
      <svg viewBox="0 0 680 262" role="img" xmlns="http://www.w3.org/2000/svg">
        <title>Composition of the 0–100 prior score, and the four tier bands</title>
        <desc>A stacked bar of 100 points split into process 30, licence 22, activity 22, fit 16 and channel 10 — the first two, 52 points, come from files that never change. A second strip below maps score ranges to tiers A to D.</desc>

        <text x="40" y="26" font-size="14" font-weight="500" fill="#23272f">Where the 100 points come from</text>

        <rect x="40"  y="44" width="180" height="34" fill="#1565c0"/>
        <rect x="220" y="44" width="132" height="34" fill="#2e7d32"/>
        <rect x="352" y="44" width="132" height="34" fill="#ef6c00"/>
        <rect x="484" y="44" width="96"  height="34" fill="#7b1fa2"/>
        <rect x="580" y="44" width="60"  height="34" fill="#5f6b7a"/>

        <path d="M40 90 L40 84 M40 90 L352 90 L352 84" fill="none" stroke="#8a94a2" stroke-width="1"/>
        <text x="196" y="106" font-size="12" fill="#5f6b7a" text-anchor="middle">documentary — 52 of 100, fixed by files</text>

        <circle cx="44" cy="128" r="4" fill="#1565c0"/>
        <text x="56" y="132" font-size="12" fill="#5f6b7a">Process 30</text>
        <circle cx="164" cy="128" r="4" fill="#2e7d32"/>
        <text x="176" y="132" font-size="12" fill="#5f6b7a">Licence 22</text>
        <circle cx="284" cy="128" r="4" fill="#ef6c00"/>
        <text x="296" y="132" font-size="12" fill="#5f6b7a">Activity 22</text>
        <circle cx="404" cy="128" r="4" fill="#7b1fa2"/>
        <text x="416" y="132" font-size="12" fill="#5f6b7a">Fit 16</text>
        <circle cx="524" cy="128" r="4" fill="#5f6b7a"/>
        <text x="536" y="132" font-size="12" fill="#5f6b7a">Channel 10</text>

        <text x="340" y="164" font-size="11" fill="#8a94a2" text-anchor="middle">50</text>
        <text x="436" y="164" font-size="11" fill="#8a94a2" text-anchor="middle">66</text>
        <text x="520" y="164" font-size="11" fill="#8a94a2" text-anchor="middle">80</text>

        <rect x="40"  y="172" width="300" height="24" fill="#1565c0" opacity="0.38"/>
        <rect x="340" y="172" width="96"  height="24" fill="#1565c0" opacity="0.58"/>
        <rect x="436" y="172" width="84"  height="24" fill="#1565c0" opacity="0.78"/>
        <rect x="520" y="172" width="120" height="24" fill="#1565c0"/>

        <text x="190" y="212" font-size="13" fill="#5f6b7a" text-anchor="middle">D · under 50</text>
        <text x="388" y="212" font-size="13" fill="#5f6b7a" text-anchor="middle">C · 50–65</text>
        <text x="478" y="212" font-size="13" fill="#5f6b7a" text-anchor="middle">B · 66–79</text>
        <text x="580" y="212" font-size="13" fill="#5f6b7a" text-anchor="middle">A · 80+</text>
      </svg>
    </div>

    <div class="table-wrap">
      <table>
        <thead>
          <tr><th>Component</th><th class="num">Max</th><th>What it scores</th></tr>
        </thead>
        <tbody>
          <tr><td><strong>Process</strong></td><td class="num">30</td>
              <td><code>open</code> 30 (guide + code of conduct + tracker) · <code>documented</code> 24 ·
                  <code>gated</code> 12 · <code>silent</code> 6 · <code>closed</code> 0</td></tr>
          <tr><td><strong>Licence</strong></td><td class="num">22</td>
              <td>Apache / MIT 22 · BSD 18 · GPL / MPL 14 · GitHub "Other" 5 · none 0</td></tr>
          <tr><td><strong>Activity</strong></td><td class="num">22</td>
              <td>≤ 14 d 22 · ≤ 30 d 18 · ≤ 60 d 14 · ≤ 90 d 9 · else 5</td></tr>
          <tr><td><strong>Fit</strong></td><td class="num">16</td>
              <td>20–499★ 16 · 500–1999★ 11 · ≥ 2000★ 6 · 5–19★ 13 · under 5★ 7</td></tr>
          <tr><td><strong>Channel</strong></td><td class="num">10</td>
              <td>Issue tracker open — 10 · closed — 0</td></tr>
        </tbody>
      </table>
    </div>

    <h3>Worked examples from the table below</h3>

    <pre><code><span class="k">ncompare</span>   96 = open 30 + Apache 22 + 27d 18 + 34★ 16 + issues 10
<span class="k">terra-ui</span>   91 = documented 24 + MIT 22 + 2d 22 + 11★ 13 + issues 10
<span class="k">LPDAAC</span>    100 = open 30 + Apache 22 + 2d 22 + 81★ 16 + issues 10
<span class="k">openmct</span>    67 = documented 24 + "Other" 5 + 4d 22 + 13,234★ 6 + issues 10</code></pre>

    <h3>What a high Score does not mean</h3>

    <p>
      It says <strong>"the paperwork is in order and the repository is warm"</strong> — not "a
      maintainer will reply". The two largest components, 52 points, come from files that never
      change: a <code>CONTRIBUTING.md</code> and a <code>LICENSE</code>.
    </p>

    <ul>
      <li>
        <code>bingo</code> scores 94 with a guide, a conduct policy and open governance — and one
        merged PR per quarter.
      </li>
      <li>
        <code>LPDAAC-Data-Resources</code> scores <strong>100</strong> and has <strong>0 open
        issues</strong>: nothing to join.
      </li>
      <li>
        <code>openmct</code> scores 67 with 193 open PRs and a dispatch of 0.14.
      </li>
    </ul>

    <p>
      That is why the ranking runs twice: the Score is the <em>prior</em> and
      <strong>Dispatch</strong> — <code>merged / (merged + open)</code> — is the <em>measurement</em>.
      Where they disagree, believe Dispatch.
    </p>

    <p>
      Two further limits: the Score is <strong>blind to language</strong>, so <code>fpp</code> scores
      94 in Scala and <code>cFS</code> 95 in C; and the fit band is the weakest component, since
      <code>spacewasm</code> (1,637★) merges 47 PRs a quarter while <code>openmct</code> (13,234★)
      merges 10.
    </p>

    <blockquote>
      <p>
        Practical reading: <strong>Score ≥ 90 tells you where to look; Dispatch tells you where to
        write.</strong>
      </p>
    </blockquote>
"""

LEAD = """
    <p class="lead">
      <a href="contribution-targets.md">contribution-targets.md</a> — 209 repositories, ranked, each
      with its reason. Commit <code>3141a9d</code>.
    </p>
"""

SUMMARY = """
    <h2>The ranking runs twice, because once is not enough</h2>

    <div class="table-wrap">
      <table>
        <thead>
          <tr><th>Pass</th><th>Source</th><th>Coverage</th><th>Sees</th></tr>
        </thead>
        <tbody>
          <tr><td><strong>Prior</strong></td><td>your captured dataset</td><td>all 209</td>
              <td>process, licence, recency, size, tracker flag</td></tr>
          <tr><td><strong>Measured</strong></td><td>GitHub API, read per repo</td><td>top 15</td>
              <td>open issues, open PRs, merges/90d, distinct authors, <strong>dispatch</strong></td></tr>
        </tbody>
      </table>
    </div>

    <p>
      I added the second pass because the first is confidently wrong in both directions, and the
      evidence was sitting one page away.
    </p>

    <h2>Three places the data was wrong, and why</h2>

    <p>
      <strong><code>LPDAAC-Data-Resources</code> scored 100 — and has 0 open issues.</strong> Guide,
      code of conduct, open tracker, pushed two days earlier: every field the dataset contains said
      yes. On the page it is a team-maintained notebook collection with one merge per quarter from one
      account. <em>An empty tracker is not an open door, it is an absent conversation.</em> Same shape
      at <code>VITALS</code>, whose dispatch of 1.00 rests on three merges — arithmetic that looks like
      excellence and means nothing.
    </p>

    <p>
      <strong><code>nasa/openmct</code> ranked 96th, and it deserves to.</strong> 13,234 stars, a
      complete guide, and a dispatch of <strong>0.14</strong>: 60 open PRs against 10 merges in 90
      days. Stars measure attention, not capacity.
    </p>

    <p>
      <strong><code>nasa/fprime</code> was penalised for being large.</strong> 11,905 stars read as
      "backlog" — measured, it merges 48 PRs a quarter from 19 people. Size and staffing are different
      things and the star count cannot tell them apart.
    </p>
"""


def esc(value: object) -> str:
    return html.escape(str(value), quote=True)


def license_label(raw: str) -> str:
    return LICENSE_LABEL.get(raw, raw or "none")


def row(index: int, r: dict, ev: dict | None, dossiers: dict[str, str]) -> str:
    lic = license_label(r["license"])
    name = r["full_name"].split("/", 1)[1]
    owner = r["full_name"].split("/", 1)[0]
    cells = [
        f'<td class="num dim">{index}</td>',
        f'<td><a href="{esc(r["url"])}" target="_blank" rel="noopener">'
        f'<span class="dim">{esc(owner)}/</span><span class="repo">{esc(name)}</span></a>'
        f'{" " + chr(10003) if ev else ""}'
        f'{dossier_link(r["full_name"], dossiers)}</td>',
        f'<td><span class="chip {esc(r["tier"])}">{esc(r["tier"])}</span></td>',
        f'<td class="num"><strong>{esc(r["score"])}</strong></td>',
        f'<td><span class="chip {esc(r["status"])}">{esc(r["status"])}</span></td>',
        f'<td class="mono">{esc(lic)}</td>',
        f'<td class="num dim">{esc(r["days"])} d</td>',
        f'<td class="num dim">{esc(r["stars"])}</td>',
        f'<td class="dim">{esc(r["language"])}</td>',
    ]
    if ev:
        cells += [
            f'<td class="num">{ev.get("merged_prs_90d", "")}</td>',
            f'<td class="num">{ev.get("open_prs", "")}</td>',
            f'<td class="num">{ev.get("dispatch", "")}</td>',
            f'<td class="num">{ev.get("open_issues", "")}</td>',
        ]
    else:
        cells += ['<td class="num dim">·</td>'] * 4
    return "          <tr>" + "".join(cells) + "</tr>\n"


def dossier_link(full_name: str, dossiers: dict[str, str]) -> str:
    """A page exists for this repository: link it from the emoji in the cell."""
    target = dossiers.get(full_name)
    if not target:
        return ""
    title = "Repository dossier: basic information and the README"
    return (
        f'<a class="dossier" href="{esc(target)}" title="{title}" '
        f'aria-label="Repository dossier for {esc(full_name)}">\U0001F4C4</a>'
    )


def load_dossiers() -> dict[str, str]:
    """Map full_name to a dossier page, derived from the file names on disk."""
    folder = ROOT / "docs" / "repos"
    if not folder.is_dir():
        return {}
    return {p.stem.replace("-", "/", 1): f"repos/{p.name}" for p in sorted(folder.glob("*.html"))}


def reading_block(c: dict, ev: dict) -> str:
    metrics = (
        f'{ev.get("open_issues")} open issues · {ev.get("open_prs")} open PRs · '
        f'{ev.get("merged_prs_90d")} merged in 90 d · {ev.get("distinct_authors")} authors · '
        f'dispatch {ev.get("dispatch")}'
    )
    title = c["full_name"].split("/", 1)[1]
    out = [
        '      <details>',
        f'        <summary><span class="mono">{esc(title)}</span>'
        f'<span class="chip {esc(c["tier"])}">{esc(c["tier"])}</span>'
        f'<span class="verdict">{esc(ev.get("verdict", ""))} · {esc(metrics)}</span></summary>',
        '        <div class="body">',
    ]
    if ev.get("contributing"):
        out.append(f'          <p><strong>Guide:</strong> {esc(ev["contributing"])}</p>')
    if ev.get("reading"):
        out.append(f'          <p><strong>Why:</strong> {esc(ev["reading"])}</p>')
    if ev.get("first_issue"):
        out.append(f'          <p><strong>Where to start:</strong> {esc(ev["first_issue"])}</p>')
    out += ["        </div>", "      </details>"]
    return "\n".join(out) + "\n"


MOVERS_NOTE = {
    "nasa/terra-ui-components": "42 merges in 90 days — the busiest reviewer in the cohort sat at #16 because it is a small repository with 11 stars, and the fit component reads small as low-signal.",
    "nasa/LPDAAC-Data-Resources": "Scored 100 on process and pushed two days ago, but the tracker has zero issues: the highest score in the dataset belongs to a repository with no conversation to join.",
    "nasa/openmct": "13,234 stars and a complete guide, yet 60 open PRs against 10 merges — capacity collapses at this scale and no field in the dataset records it.",
    "nasa/bingo": "The only repository here with guide, conduct <em>and</em> governance, and one merged PR per quarter: process is not capacity.",
    "nasa/gesdisc-meditor": "20 open issues against 2 merges in 90 days — issues accumulate faster than they close, so a new issue is a long wait.",
    "nasa/spacewasm": "1,637 stars but 47 merges and 10 authors: large did not mean slow here, which is why the fit penalty is a weak component.",
    "nasa/VITALS": "A dispatch ratio of 1.00 on three merges — arithmetic that looks like excellence and means nothing.",
    "nasa/GEDI-Data-Resources": "Scored 100 like its sibling: 'open' is a documentary fact about a guide and a tracker flag, not an activity measure. One merge per quarter from one account.",
    "nasa/mmt": "Prior put it fifth on recency and licence; the page shows 18 open PRs against 16 merges, so the queue never shrinks. Recency of the default branch hides review latency.",
    "nasa/fpp": "Six places better than the prior: 45 merges against 3 open PRs is the best dispatch in the cohort, and only the page could show it.",
    "nasa/cFE": "Thirteen places better on throughput (34 merges) — but 41 open PRs is the backlog the prior's fit penalty was reaching for, arrived at by accident rather than by measurement.",
    "nasa/fprime": "Prior penalised 11,905 stars as 'a large project with a backlog'; measured, it merges 48 PRs a quarter from 19 people. It is large and staffed, which the star count cannot distinguish.",
}

SORT_JS = """
(function () {
  var table = document.querySelector('table.long');
  if (!table || !table.tHead || !table.tBodies.length) return;
  var tbody = table.tBodies[0];
  var heads = Array.prototype.slice.call(table.tHead.rows[0].cells);
  // Every repository row is followed by its description row; sorting one without
  // the other would leave prose attached to the wrong project, so rows travel in pairs.
  var original = [];
  Array.prototype.forEach.call(tbody.rows, function (row) {
    if (row.classList.contains('desc') && original.length) {
      original[original.length - 1].push(row);
    } else {
      original.push([row]);
    }
  });
  var position = new Map();
  original.forEach(function (pair, i) { position.set(pair[0], i); });
  var state = { index: null, dir: 0 };

  var STATUS_ORDER = ['open', 'documented', 'silent', 'gated', 'closed', 'unscanned'];
  var TIER_ORDER = ['A', 'B', 'C', 'D'];

  function cellText(row, i) {
    var cell = row.cells[i];
    return cell ? cell.textContent.replace(/ +/g, ' ').trim() : '';
  }

  function value(row, i, type) {
    var raw = cellText(row, i);
    if (raw === '' || raw === '·') return null;
    if (type === 'num') {
      var n = parseFloat(raw.replace(/[^0-9.]/g, ''));
      return isNaN(n) ? null : n;
    }
    if (type === 'tier') {
      var t = TIER_ORDER.indexOf(raw.charAt(0));
      return t < 0 ? null : t;
    }
    if (type === 'status') {
      var s = STATUS_ORDER.indexOf(raw);
      return s < 0 ? null : s;
    }
    if (type === 'repo') return raw.split('✓').join('').trim().toLowerCase();
    return raw.toLowerCase();
  }

  function paint(index, dir) {
    heads.forEach(function (h, i) {
      h.setAttribute('aria-sort', (i === index && dir !== 0) ? (dir > 0 ? 'ascending' : 'descending') : 'none');
    });
  }

  function apply(index, dir) {
    var type = heads[index].getAttribute('data-type') || 'text';
    var rows = original.slice();
    if (dir !== 0) {
      rows.sort(function (a, b) {
        var va = value(a[0], index, type);
        var vb = value(b[0], index, type);
        // An unmeasured cell is not the smallest value: it stays at the bottom
        // in both directions, so "no data" never reads as "worst".
        if (va === null && vb === null) return position.get(a[0]) - position.get(b[0]);
        if (va === null) return 1;
        if (vb === null) return -1;
        if (va < vb) return -dir;
        if (va > vb) return dir;
        return position.get(a[0]) - position.get(b[0]);
      });
    }
    var frag = document.createDocumentFragment();
    rows.forEach(function (pair) { pair.forEach(function (row) { frag.appendChild(row); }); });
    tbody.appendChild(frag);
    paint(index, dir);
  }

  function cycle(index) {
    if (state.index !== index) { state.index = index; state.dir = 1; }
    else if (state.dir === 1) { state.dir = -1; }
    else if (state.dir === -1) { state.dir = 0; }
    else { state.dir = 1; }
    if (state.dir === 0) state.index = null;
    apply(index, state.dir);
  }

  heads.forEach(function (head, i) {
    head.addEventListener('click', function () { cycle(i); });
    head.addEventListener('keydown', function (event) {
      if (event.key === 'Enter' || event.key === ' ') { event.preventDefault(); cycle(i); }
    });
  });
})();
"""
LIMITS = """
    <h2>Method and limits</h2>

    <p>
      <strong>Prior score</strong> (all 209): process 30 · licence 22 · activity 22 · fit 16 ·
      channel 10. Tiers: A ≥ 80, B 66–79, C 50–65, D &lt; 50. The components and what each one
      scores are in <a href="#score">What the Score means</a>; the full method is in
      <a href="contribution-targets.md">contribution-targets.md</a>.
    </p>

    <p>
      <strong>Measured</strong> (15, marked ✔): open issues, open PRs, pulls merged in the 90 days
      before the capture, distinct authors, and dispatch = <code>merged / (merged + open)</code>.
    </p>

    <ul>
      <li>
        Rows 1–15 carry measured evidence and are ordered by it. Rows 16–209 are ordered by the prior
        and were never opened — the boundary is not a like-for-like comparison.
      </li>
      <li>Weights are judgement, not regression. They are written out so you can disagree with them.</li>
      <li>
        The fit component (stars → band) is the weakest part: <code>spacewasm</code> and
        <code>fprime</code> both broke it, from opposite directions.
      </li>
      <li>
        No contributor affiliations were verified. Where a reading says handles "do not look like staff
        accounts", that is an observation about handles, not a fact about people.
      </li>
      <li>
        Small samples are labelled in the readings. A dispatch of 1.00 built on three merges and no open
        PRs is not evidence of responsiveness; it is an absence of data.
      </li>
    </ul>
"""


def main() -> int:
    with CSV_IN.open(encoding="utf-8-sig") as fh:
        rows = list(csv.DictReader(fh))
    # The ranking CSV is deliberately narrow; the prose needs the description and the
    # probe flags, which live in the enriched dataset produced by the earlier stages.
    with ENRICHED.open(encoding="utf-8-sig") as fh:
        enriched = {r["FullName"]: r for r in csv.DictReader(fh)}
    evidence_all = {e["full_name"]: e for e in json.loads(EVIDENCE.read_text(encoding="utf-8"))["verified"]}

    by_name = {r["full_name"]: r for r in rows}
    cohort = sorted(evidence_all.values(), key=lambda e: e["measured_rank"])

    # Order: measured cohort first, in measured order, then the rest by prior score.
    ordered: list[tuple[dict, dict | None]] = []
    for ev in cohort:
        ordered.append((by_name[ev["full_name"]], ev))
    rest = [r for r in rows if r["verified"] != "yes"]
    ordered += [(r, None) for r in rest]

    assert len(ordered) == len(rows), f"{len(ordered)} != {len(rows)}"

    dossiers = load_dossiers()
    body_rows = "".join(
        row(i, r, ev, dossiers) + desc_row(r, enriched.get(r["full_name"]), ev, 13)
        for i, (r, ev) in enumerate(ordered, 1)
    )

    # prior_rank is the CSV rank: the two files are generated by the same run, so the
    # CSV is the authority on where the prior put each repository.
    for e in cohort:
        e["prior_rank"] = int(by_name[e["full_name"]]["rank"])

    movers = sorted(
        ((by_name[e["full_name"]], e) for e in cohort),
        key=lambda t: t[1]["prior_rank"] - t[1]["measured_rank"],
    )
    mover_rows = []
    for r, ev in movers:
        delta = ev["prior_rank"] - ev["measured_rank"]
        if abs(delta) < 3:
            continue
        note = MOVERS_NOTE.get(r["full_name"], "")
        mover_rows.append(
            f"          <tr><td><a href=\"{esc(r['url'])}\" target=\"_blank\" rel=\"noopener\">"
            f"{esc(r['full_name'])}</a></td>"
            f"<td class=\"num\">{ev['prior_rank']}</td>"
            f"<td class=\"num\">{ev['measured_rank']}</td><td>{esc(note)}</td></tr>\n"
        )

    readings = "".join(reading_block(by_name[e["full_name"]], e) for e in cohort)

    doc = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Contribution targets — all 209 candidates, ranked</title>
<meta name="description" content="All 209 NASA repositories pushed within four months, ordered from most to least likely to review an outside pull request, with the reason for each position.">
<style>{CSS}</style>
</head>
<body>
<div class="page">

  <header class="top">
    <p class="eyebrow">Open Aerospace Engineering · contribution analysis</p>
    <h1>Contribution targets — all 209, ranked</h1>
    <p class="meta">
      29 November 2026 · 209 repositories pushed within four months · {"15"} measured, 194 from the
      prior · source <a href="contribution-targets.md">contribution-targets.md</a> ·
      <a href="contribution-targets-report.html">read it as a document</a>
    </p>
  </header>

  <main>

    <div class="prose">{LEAD}{SUMMARY}
{SCORE_SECTION}
      <h2>All 209 candidates — most to least likely</h2>

      <p>
        Ordered by measured rank for rows 1–15 (✔), then by prior score. Column meaning and the
        scoring weights are in <a href="#limits">Method and limits</a>.
      </p>
    </div>

    <div class="table-wrap fluid">
      <table class="long">
        <thead>
          <tr>
            <th class="num sortable" data-type="num" tabindex="0" aria-sort="none" title="Sort by prior rank">#</th>
            <th class="sortable" data-type="repo" tabindex="0" aria-sort="none" title="Sort by repository name">Repository</th>
            <th class="sortable" data-type="tier" tabindex="0" aria-sort="none" title="Sort by tier A to D">Tier</th>
            <th class="num sortable" data-type="num" tabindex="0" aria-sort="none" title="Sort by prior score">Score</th>
            <th class="sortable" data-type="status" tabindex="0" aria-sort="none" title="Sort by contribution status">Status</th>
            <th class="sortable" data-type="text" tabindex="0" aria-sort="none" title="Sort by licence">Licence</th>
            <th class="num sortable" data-type="num" tabindex="0" aria-sort="none" title="Sort by days since last push">Last push</th>
            <th class="num sortable" data-type="num" tabindex="0" aria-sort="none" title="Sort by stars">★</th>
            <th class="sortable" data-type="text" tabindex="0" aria-sort="none" title="Sort by language">Language</th>
            <th class="num sortable" data-type="num" tabindex="0" aria-sort="none" title="Sort by merged PRs (measured only)">Merged</th>
            <th class="num sortable" data-type="num" tabindex="0" aria-sort="none" title="Sort by open PRs (measured only)">Open PRs</th>
            <th class="num sortable" data-type="num" tabindex="0" aria-sort="none" title="Sort by dispatch ratio (measured only)">Dispatch</th>
            <th class="num sortable" data-type="num" tabindex="0" aria-sort="none" title="Sort by open issues (measured only)">Issues</th>
          </tr>
        </thead>
        <tbody>
{body_rows}        </tbody>
      </table>
    </div>

    <div class="prose">
      <p class="meta" style="margin-top:2px">
        13 columns · ✔ = page-level verification · · = not measured · scrolls sideways on narrow screens.
      </p>

      <h2>Where the prior was wrong</h2>

      <p>
        The gap between the two orders is the useful part of this document. Every one of these was
        invisible to the dataset and visible on the page.
      </p>

      <div class="table-wrap">
        <table>
          <thead>
            <tr><th>Repository</th><th class="num">Prior rank</th><th class="num">Measured rank</th>
                <th>What the data could not see</th></tr>
          </thead>
          <tbody>
{''.join(mover_rows)}          </tbody>
        </table>
      </div>

      <h2>The 15 measured readings</h2>

      <p>
        Collapsed for readability. Each states the measured numbers, the contribution guide, why the
        probability is what it is, and where to start.
      </p>
{readings}
      <h2 id="limits">Method and limits</h2>
{LIMITS.split('<h2>Method and limits</h2>', 1)[1]}
      <footer class="foot">
        Generated by <code>tools/render_targets_html.py</code> from
        <code>db/contribution_targets.csv</code> and <code>db/target_evidence.json</code>. Analysis of
        29 November 2026 · full method and per-repository readings:
        <a href="contribution-targets.md">contribution-targets.md</a> ·
        context <a href="../AI_CONTEXT.md">AI_CONTEXT.md</a>
      </footer>
    </div>

  </main>
</div>
<script>{SORT_JS}</script>
</body>
</html>
"""

    HTML_OUT.write_text(doc, encoding="utf-8")
    print(f"rows written : {len(ordered)}")
    print(f"measured     : {len(cohort)}")
    print(f"movers       : {len(mover_rows)}")
    print(f"bytes        : {len(doc.encode('utf-8')):,}")
    print(f"wrote        : {HTML_OUT.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
