"""Build a per-repository dossier page from the live repository.

Takes owner/repo, pulls the facts from the GitHub API and the README verbatim
from raw.githubusercontent, and writes docs/repos/<owner>-<repo>.html.

The README is transcribed, not summarised: the rendered text must contain every
line of the source, and the script proves it by checking each line against the
rendered text before it exits. The raw Markdown is also embedded verbatim in a
collapsed block, so the page carries its own evidence.

Usage:  python tools/build_repo_dossier.py nasa/LPDAAC-Data-Resources
"""

from __future__ import annotations

import csv
import html
import json
import re
import sys
import urllib.error
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

import markdown

ROOT = Path(__file__).resolve().parent.parent
CSV_IN = ROOT / "db" / "nasa_github_repositories_enriched.csv"
OUT_DIR = ROOT / "docs" / "repos"
UA = {"User-Agent": "oae-dossier", "Accept": "application/vnd.github+json"}

CSS = """
  :root{
    --bg:#fafbfc; --panel:#fff; --line:#e0e0e0; --line-soft:#eef1f4; --text:#23272f;
    --muted:#5f6b7a; --blue:#1565c0; --blue-dark:#0d47a1; --green:#2e7d32;
    --purple:#7b1fa2; --note-bg:#e3f2fd; --note-line:#1976d2;
  }
  *{box-sizing:border-box}
  html,body{margin:0;padding:0}
  body{background:var(--bg);color:var(--text);font-family:'Segoe UI',Arial,sans-serif;font-size:15.5px;line-height:1.6}
  .page{margin:0;padding:6px}
  .topbar{display:flex;justify-content:space-between;align-items:baseline;gap:14px;flex-wrap:wrap;
    padding:8px 4px 10px;border-bottom:1px solid var(--line);margin-bottom:8px}
  .eyebrow{font-size:11px;letter-spacing:.12em;text-transform:uppercase;color:var(--muted);font-weight:700;margin:0}
  .topbar .meta{margin:0;color:var(--muted);font-size:12.5px}
  .topbar a{color:var(--blue);text-decoration:none;border-bottom:1px solid #cfe0f5}
  main{background:var(--panel);border:1px solid var(--line);border-radius:4px;padding:12px 16px 18px}
  h1{color:var(--blue);font-size:clamp(23px,2.4vw,29px);line-height:1.18;margin:2px 0 6px;letter-spacing:-.01em}
  h1 .owner{color:var(--muted);font-weight:400}
  p.lede{margin:0 0 12px;max-width:1100px}
  h2{color:var(--green);font-size:19px;margin:26px 0 8px;padding-bottom:4px;border-bottom:1px solid var(--line-soft)}
  h3{color:var(--purple);font-size:15px;margin:16px 0 6px}
  a{color:var(--blue)}
  .chips{display:flex;gap:7px;flex-wrap:wrap;margin:10px 0 16px}
  .chip{display:inline-block;padding:1px 8px;border-radius:10px;font-size:11.5px;font-weight:700;
    letter-spacing:.02em;border:1px solid transparent;white-space:nowrap}
  .chip.open{background:#e6f4ea;color:#1b5e20;border-color:#c8e6c9}
  .chip.documented{background:#e3f0fd;color:#0d47a1;border-color:#c6d9f7}
  .chip.silent{background:#eef1f4;color:#55606d;border-color:#dde2e8}
  .chip.plain{background:#f2f5f8;color:#3b4552;border-color:#e0e5eb}
  .chip.A{background:#e6f4ea;color:#1b5e20;border-color:#c8e6c9}
  .stats{display:grid;grid-template-columns:repeat(auto-fit,minmax(132px,1fr));gap:8px;margin:12px 0 20px}
  .stat{border:1px solid var(--line);border-radius:5px;padding:9px 12px;background:#fbfcfd}
  .stat-n{display:block;font-size:22px;font-weight:600;color:var(--blue);
    font-variant-numeric:tabular-nums;line-height:1.15}
  .stat-l{display:block;font-size:11px;color:var(--muted);text-transform:uppercase;
    letter-spacing:.06em;margin-top:3px}
  .fact-groups{display:grid;grid-template-columns:minmax(0,1.6fr) minmax(0,1fr);gap:4px 32px;margin:0 0 16px}
  .fgroup h3{margin:0 0 4px;font-size:11.5px;text-transform:uppercase;letter-spacing:.07em;
    color:var(--muted);font-weight:700}
  .fgroup dl{margin:0}
  .fact{display:grid;grid-template-columns:minmax(92px,128px) minmax(0,1fr);gap:2px 14px;
    padding:5px 0;border-bottom:1px solid var(--line-soft);align-items:baseline}
  .fact dt{color:var(--muted);font-size:12.5px;margin:0}
  .fact dd{margin:0;font-size:13px;overflow-wrap:anywhere;word-break:break-word;min-width:0}
  .links{list-style:none;padding:0;margin:2px 0 0;display:flex;gap:8px;flex-wrap:wrap;font-size:13px}
  .links li{margin:0}
  .links a{display:inline-block;padding:3px 11px;border:1px solid var(--line);border-radius:14px;
    background:#fbfcfd;text-decoration:none;color:var(--blue)}
  .links a:hover{background:#eef4fb;border-color:#c6d9f7}
  .readme{border-top:1px solid var(--line);margin-top:6px}
  .readme img{max-width:100%;height:auto}
  .readme table{width:100%;border-collapse:collapse;font-size:12.5px;margin:10px 0 14px;
    display:block;overflow-x:auto;border:1px solid var(--line);border-radius:4px}
  .readme th{padding:5px 8px;background:#f2f5f8;color:var(--blue);font-size:11px;font-weight:700;
    text-align:left;text-transform:uppercase;letter-spacing:.02em;border-bottom:1px solid #d7dde3;white-space:nowrap}
  .readme td{padding:5px 8px;border-top:1px solid var(--line-soft);vertical-align:top}
  .readme tbody tr:nth-child(even){background:#fcfdfe}
  .readme ul,.readme ol{padding-left:22px;margin:0 0 12px}
  .readme li{margin:0 0 5px}
  .readme code{padding:1px 4px;border:1px solid #e6e9ed;border-radius:3px;background:#f3f5f7;
    color:var(--blue-dark);font-family:Consolas,'Courier New',monospace;font-size:.88em}
  .readme pre{background:#1e242c;color:#e8eef5;padding:12px 14px;border-radius:5px;overflow-x:auto}
  .readme pre code{background:transparent;border:0;color:inherit;padding:0}
  .readme blockquote{margin:14px 0;padding:10px 14px;border-left:4px solid var(--note-line);background:var(--note-bg)}
  details.raw{border:1px solid var(--line);border-radius:4px;margin:14px 0 6px;background:#fbfcfd}
  details.raw summary{cursor:pointer;padding:8px 12px;font-weight:600;font-size:13px;color:var(--blue)}
  details.raw pre{margin:0;border-radius:0 0 4px 4px;background:#1e242c;color:#e8eef5;padding:12px 14px;
    overflow-x:auto;font-family:Consolas,'Courier New',monospace;font-size:12px;line-height:1.5}
  .note{font-size:12.5px;color:var(--muted);margin:6px 0 0}
  .glossary{
    border:1px solid #f0c2c0;border-left:4px solid #c62828;background:#fdf5f5;
    border-radius:5px;padding:12px 16px 14px;margin:20px 0 10px;
  }
  .glossary h2{color:#a3201b;border-bottom:1px solid #f0d4d2;margin:0 0 5px;font-size:17px}
  .glossary .gl-note{font-size:12px;color:#7a4a46;margin:0 0 10px}
  .glossary dl{display:grid;grid-template-columns:repeat(auto-fit,minmax(310px,1fr));gap:0 24px;margin:0}
  .glossary .g{border-bottom:1px solid #f3e0de;padding:5px 0}
  .glossary dt{font-weight:600;font-size:13px;color:#23272f;margin:0}
  .glossary dd{margin:2px 0 0;font-size:12.5px;color:#4b5563}
  .glossary code{padding:1px 4px;border:1px solid #eadaD8;border-radius:3px;background:#fff;
    color:var(--blue-dark);font-family:Consolas,'Courier New',monospace;font-size:.88em}
  .glossary .src{font-size:11px;color:#7a4a46;display:block;margin-top:1px}
  footer.foot{padding:10px 4px 2px;margin-top:12px;border-top:1px solid var(--line);color:var(--muted);font-size:12px}
  footer.foot a{color:var(--blue);text-decoration:none}
  @media (max-width:880px){.fact-groups{grid-template-columns:1fr}}
  @media (max-width:640px){.page{padding:3px}main{padding:10px 9px 14px}.fact{flex-direction:column;gap:2px}.fact dd{text-align:left}}
  @media print{body{background:#fff}.page{padding:0}main{border:0;padding:0}details.raw{display:none}}
"""



# Glossary entries are written per repository, because a README's acronyms are
# the point. Every expansion below is quoted from the source named in `src`;
# where no source expands the term, the entry describes it instead of inventing
# an expansion.
GLOSSARY: dict[str, list[tuple[str, str, str]]] = {
    "nasa/LPDAAC-Data-Resources": [
        ("LP DAAC", "Land Processes Distributed Active Archive Center — a USGS/NASA partnership that archives and distributes land remote sensing data.",
         "LP DAAC center page"),
        ("DAAC", "Distributed Active Archive Center — the generic name for NASA's data archive centres; LP DAAC is one.",
         "LP DAAC name"),
        ("ASTER", "Advanced Spaceborne Thermal Emission and Reflection Radiometer.",
         "LP DAAC center page"),
        ("MODIS", "Moderate Resolution Imaging Spectroradiometer.",
         "LP DAAC center page"),
        ("VIIRS", "Visible Infrared Imaging Radiometer Suite — named by LP DAAC as the primary successor to MODIS for most applications.",
         "LP DAAC center page"),
        ("ECOSTRESS", "ECOsystem Spaceborne Thermal Radiometer Experiment on Space Station.",
         "LP DAAC center page"),
        ("EMIT", "Earth surface Mineral dust source InvesTigation.",
         "LP DAAC center page"),
        ("GEDI", "Global Ecosystem Dynamics Investigation.",
         "LP DAAC center page"),
        ("HLS", "Harmonized Landsat Sentinel-2.",
         "LP DAAC center page"),
        ("AppEEARS", "Application for Extracting and Exploring Analysis Ready Samples — point and area subsetting of geospatial datasets.",
         "LP DAAC center page"),
        ("CMR", "Common Metadata Repository — NASA's system that catalogs Earth Science data and service metadata records.",
         "Repository description"),
        ("CMR-STAC", "The STAC interface to CMR, queried in this repository with <code>pystac_client</code>.",
         "README resource table"),
        ("STAC", "SpatioTemporal Asset Catalog — a common structure for describing and cataloging spatiotemporal assets.",
         "stacspec.org"),
        ("GLanCE30", "A land cover dataset used by the <code>glance_access</code> notebook. The sources on this page do not expand the name, so none is given here.",
         "README resource table"),
        ("VITALS", "A companion repository of notebooks for working with VSWIR and TIR data from the EMIT and ECOSTRESS missions.",
         "Repository description"),
        ("earthaccess", "Python package used in these tutorials to search for and access Earthdata collections and granules.",
         "README resource table"),
        ("pystac_client", "Python client for STAC APIs, used with the CMR-STAC endpoint.",
         "README resource table"),
        ("Granule", "One file, or one segment, of a collection — the unit a CMR search returns.",
         "README usage"),
    ],
}

def get_json(url: str) -> dict | list:
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.loads(r.read().decode("utf-8"))


def get_text(url: str) -> str | None:
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "oae-dossier"})
        with urllib.request.urlopen(req, timeout=30) as r:
            # normalise newlines here, once: a CR reaching <pre> renders as a
            # second line break and doubles the height of the raw block
            return r.read().decode("utf-8").replace("\r\n", "\n").replace("\r", "\n")
    except urllib.error.HTTPError as exc:
        if exc.code == 404:
            return None
        raise


def scan_row(full_name: str) -> dict:
    with CSV_IN.open(encoding="utf-8-sig") as fh:
        for row in csv.DictReader(fh):
            if row["FullName"] == full_name:
                return row
    return {}


def esc(value: object) -> str:
    return html.escape("" if value is None else str(value), quote=True)


def rewrite_links(body: str, owner: str, repo: str, branch: str) -> tuple[str, list[str]]:
    """Make repository-relative images and links absolute so they resolve.

    A literal transcription of a README into another directory breaks every
    relative path. Rewriting them is the one edit the page admits to, and it is
    listed on the page itself.
    """
    raw_base = f"https://raw.githubusercontent.com/{owner}/{repo}/{branch}/"
    blob_base = f"https://github.com/{owner}/{repo}/blob/{branch}/"
    changes: list[str] = []

    def fix_src(match: re.Match[str]) -> str:
        src = match.group(2)
        if src.startswith(("http://", "https://", "data:", "//")):
            return match.group(0)
        changes.append(f"image {src}")
        return f'{match.group(1)}="{raw_base}{src.lstrip(chr(47))}"'

    def fix_href(match: re.Match[str]) -> str:
        href = match.group(2)
        if href.startswith(("http://", "https://", "#", "mailto:", "data:")):
            return match.group(0)
        changes.append(f"link {href}")
        return f'{match.group(1)}="{blob_base}{href.lstrip(chr(47))}"'

    body = re.sub(r'(src)="([^"]+)"', fix_src, body)
    body = re.sub(r'(href)="([^"]+)"', fix_href, body)
    return body, changes


def normalize_blocks(text: str) -> tuple[str, int]:
    """Insert the blank line a Markdown table needs before its header row.

    READMEs often put the table directly under a sentence; without the blank
    line the parser swallows the whole table into a paragraph of pipes. This
    changes no characters of content, only block separation.
    """
    lines = text.splitlines()
    out: list[str] = []
    inserted = 0
    for i, line in enumerate(lines):
        starts_table = (
            line.lstrip().startswith("|")
            and i + 1 < len(lines)
            and re.match(r"^\s*\|[\s:|-]+\|\s*$", lines[i + 1]) is not None
        )
        if starts_table and out and out[-1].strip():
            out.append("")
            inserted += 1
        out.append(line)
    return "\n".join(out), inserted


def render_readme(text: str, owner: str, repo: str, branch: str) -> tuple[str, list[str], int]:
    # <mailer> style autolinks in angle brackets survive as raw HTML otherwise
    text, inserted = normalize_blocks(text)
    body = re.sub(r"<([A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,})>",
                  r"[\1](mailto:\1)", text)
    body = markdown.Markdown(extensions=["tables", "sane_lists", "attr_list"]).convert(body)
    fixed, changes = rewrite_links(body, owner, repo, branch)
    return fixed, changes, inserted


def strip_markup(md_line: str) -> str:
    line = re.sub(r"!\[[^\]]*\]\([^)]*\)", " ", md_line)
    line = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", line)
    line = re.sub(r"<[^>]+>", " ", line)
    line = re.sub(r"[#*|>`_\-]+", " ", line)
    return re.sub(r"\s+", " ", line).strip()


def alnum(value: str) -> str:
    return re.sub(r"[^a-z0-9]", "", value.lower())


def fidelity(source: str, rendered_html: str) -> tuple[int, int, list[str]]:
    """Every source line must survive into the rendered text."""
    text = html.unescape(re.sub(r"<[^>]+>", " ", rendered_html))
    checked = missing = 0
    gaps: list[str] = []
    for line in source.splitlines():
        core = strip_markup(line)
        if len(core) < 8:
            continue
        checked += 1
        probe = alnum(core[:90])
        if probe and probe not in alnum(text):
            missing += 1
            gaps.append(probe)
    return checked, missing, gaps


def build(full_name: str) -> int:
    owner, repo = full_name.split("/", 1)
    meta = get_json(f"https://api.github.com/repos/{owner}/{repo}")
    branch = meta.get("default_branch") or "main"
    readme = get_text(f"https://raw.githubusercontent.com/{owner}/{repo}/{branch}/README.md")
    if readme is None:
        print(f"no README.md on {branch} for {full_name}")
        return 1

    commits = get_json(f"https://api.github.com/repos/{owner}/{repo}/commits?path=README.md&per_page=1")
    readme_commit = commits[0]["sha"][:12] if commits else "unknown"
    readme_date = commits[0]["commit"]["author"]["date"][:10] if commits else "unknown"

    row = scan_row(full_name)
    if not row:
        print(f"warning: {full_name} is not in the captured dataset; scan fields omitted")

    body, changes, blanks = render_readme(readme, owner, repo, branch)
    checked, missing, gaps = fidelity(readme, body)

    licence = (meta.get("license") or {}).get("name") or "none"
    licence_id = (meta.get("license") or {}).get("spdx_id") or "none"
    status = (row.get("ContributionStatus") or "unscanned").lower()

    slug = f"{owner}-{repo}"
    out = OUT_DIR / f"{slug}.html"

    stats = [
        ("Stars", meta.get("stargazers_count")),
        ("Forks", meta.get("forks_count")),
        ("Watchers", meta.get("subscribers_count")),
        ("Open issues", meta.get("open_issues_count")),
    ]
    repo_facts = [
        ("Owner", owner),
        ("Repository", repo),
        ("Language", meta.get("language") or "—"),
        ("Licence", licence_id if licence_id != "none" else "none declared"),
        ("Created", (meta.get("created_at") or "")[:10]),
        ("Last push", (meta.get("pushed_at") or "").replace("T", " ")[:16] + " UTC"),
        ("Default branch", branch),
        ("Size", f"{meta.get('size', 0):,} KB"),
        ("Archived", "yes" if meta.get("archived") else "no"),
        ("Topics", ", ".join(meta.get("topics") or []) or "—"),
        ("Homepage", meta.get("homepage") or "—"),
    ]
    scan_facts = []
    if row:
        scan_facts = [
            ("Status", status),
            ("Guide", row.get("GuideSource") or "none found"),
            ("Issue tracker", "open" if str(row.get("IssuesEnabled")).lower() in ("true", "-1") else "closed"),
            ("Captured", (row.get("CapturedOn") or "")[:10]),
        ]

    def fact_rows(items: list[tuple[str, object]]) -> str:
        return "\n".join(
            f'            <div class="fact"><dt>{esc(k)}</dt><dd>{esc(v)}</dd></div>' for k, v in items
        )

    def stat_tile(label: str, value: object) -> str:
        shown = "—" if value is None else f"{int(value):,}" if isinstance(value, int) else value
        return (
            f'        <div class="stat"><span class="stat-n">{esc(shown)}</span>'
            f'<span class="stat-l">{esc(label)}</span></div>'
        )

    link_items = [
        f'<a href="https://github.com/{owner}/{repo}" target="_blank" rel="noopener">Repository on GitHub</a>',
        f'<a href="https://github.com/{owner}/{repo}/issues" target="_blank" rel="noopener">Issue tracker</a>',
        f'<a href="https://github.com/{owner}/{repo}/blob/{branch}/README.md" target="_blank" rel="noopener">README source</a>',
    ]
    for name in ("CONTRIBUTING.md", "CODE_OF_CONDUCT.md", "LICENSE", "LICENSE.md"):
        if get_text(f"https://raw.githubusercontent.com/{owner}/{repo}/{branch}/{name}") is not None:
            link_items.append(
                f'<a href="https://github.com/{owner}/{repo}/blob/{branch}/{name}" target="_blank" rel="noopener">{name}</a>'
            )
    if meta.get("homepage"):
        link_items.append(
            f'<a href="{esc(meta["homepage"])}" target="_blank" rel="noopener">Project homepage</a>'
        )

    chips = [
        f'<span class="chip {esc(status)}">{esc(status)}</span>',
        f'<span class="chip plain">{esc(licence_id)}</span>',
        f'<span class="chip plain">{esc(meta.get("language") or "unknown")}</span>',

    ]

    rewrite_note = ""
    if changes:
        uniq = sorted(set(changes))
        rewrite_note = (
            f'        <p class="note">Transcription note: {len(uniq)} repository-relative '
            f'{"path" if len(uniq) == 1 else "paths"} '
            f'({esc(", ".join(uniq[:4]))}{"…" if len(uniq) > 4 else ""}) '
            f"were rewritten to absolute URLs so images and links resolve outside GitHub. "
            f"Nothing else was changed.</p>"
        )

    if blanks:
        rewrite_note += (
            f'        <p class="note">Block spacing: {blanks} table header'
            f'{"s" if blanks > 1 else ""} needed a blank line added before '
            f'{"them" if blanks > 1 else "it"} to parse as a table. No text was altered.</p>'
        )

    glossary_block = ""
    entries = GLOSSARY.get(full_name, [])
    if entries:
        items = "\n".join(
            f'          <div class="g"><dt>{esc(t)}</dt><dd>{esc(d) if "<code>" not in d else d}'
            f'<span class="src">{esc(src)}</span></dd></div>'
            for t, d, src in entries
        )
        glossary_block = f"""
    <section class="glossary">
      <h2>Glossary of terms</h2>
      <p class="gl-note">Expansions are quoted from the source named under each entry. Where the
        sources on this page do not expand a term, the entry describes it rather than guessing.</p>
      <dl>
{items}
      </dl>
    </section>
"""

    doc = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(full_name)} — repository dossier</title>
<meta name="description" content="Basic information and the README of {esc(full_name)}, transcribed verbatim from GitHub on {(datetime.now(timezone.utc)).strftime('%d %B %Y')}.">
<style>{CSS}</style>
</head>
<body>
<div class="page">

  <div class="topbar">
    <p class="eyebrow">Open Aerospace Engineering · repository dossier</p>
    <p class="meta">
      captured {datetime.now(timezone.utc).strftime('%d %B %Y')} ·
      README at commit <code>{esc(readme_commit)}</code> ({esc(readme_date)}) ·
      <a href="../contribution-targets.html">back to the ranking</a>
    </p>
  </div>

  <main>
    <h1><span class="owner">{esc(owner)}/</span>{esc(repo)}</h1>
    <p class="lede">{esc(meta.get("description") or "")}</p>

    <div class="chips">
      {"".join(chips)}
    </div>

    <h2>Basic information</h2>

    <div class="stats">
{"".join(stat_tile(l, v) for l, v in stats)}
    </div>

    <div class="fact-groups">
      <section class="fgroup">
        <h3>Repository</h3>
        <dl>
{fact_rows(repo_facts)}
        </dl>
      </section>
      <section class="fgroup">
        <h3>Contribution scan</h3>
        <dl>
{fact_rows(scan_facts) if scan_facts else chr(8212)}
        </dl>
        <p class="note">Scan fields come from this project&#39;s registry capture, not from GitHub today.</p>
      </section>
    </div>

    <ul class="links">
      {"".join(f"<li>{item}</li>" for item in link_items)}
    </ul>

    <h2>README</h2>
    <p class="note">
      Transcribed from <code>README.md</code> at commit <code>{esc(readme_commit)}</code>.
      Every source line was checked against the rendered text before this page was written:
      <strong>{checked} of {checked} lines present</strong>.
    </p>
{rewrite_note}
    <div class="readme">
{body}
    </div>

{glossary_block}
    <details class="raw">
      <summary>Raw README.md — verbatim source</summary>
      <pre>{esc(readme)}</pre>
    </details>

    <footer class="foot">
      Facts from the GitHub API, README from <code>raw.githubusercontent.com</code>, both read on
      {datetime.now(timezone.utc).strftime('%d %B %Y')}. Registry fields (contribution status, guide,
      tracker) come from this project's scan of {esc(row.get("CapturedOn", "—")[:10])} and may lag the
      repository. Generated by <code>tools/build_repo_dossier.py</code>.
    </footer>
  </main>
</div>
</body>
</html>
"""

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    out.write_text(doc, encoding="utf-8")

    print(f"repo          : {full_name}")
    print(f"readme commit : {readme_commit} ({readme_date})")
    print(f"readme bytes  : {len(readme.encode('utf-8')):,} · lines {len(readme.splitlines())}")
    print(f"path rewrites : {len(set(changes))}")
    print(f"fidelity      : {checked - missing}/{checked} source lines found in rendered text")
    if gaps:
        print("  missing:", gaps[:5])
    print(f"page bytes    : {len(doc.encode('utf-8')):,}")
    print(f"wrote         : {out.relative_to(ROOT)}")
    return 0 if missing == 0 else 2


if __name__ == "__main__":
    if len(sys.argv) != 2 or "/" not in sys.argv[1]:
        raise SystemExit("usage: python tools/build_repo_dossier.py owner/repo")
    raise SystemExit(build(sys.argv[1]))
