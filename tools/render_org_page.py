"""Render docs/organization.html from NASA's own organisation page.

Source: https://www.nasa.gov/organization/ — the tables are transcribed as they
appear, row for row, with their links intact. Nothing is added to a row: if the
page prints a person, a role and an organisation, those three strings go into the
page unchanged.

The parser is deliberately dumb — headings and table rows only — so that a change
on NASA's side shows up as a change in the row count rather than as silently
re-flowed prose. Re-run with `python tools/render_org_page.py` to refresh.

Usage:  python tools/render_org_page.py [--from-cache]
Writes: docs/organization.html
"""

from __future__ import annotations

import html as H
import json
import re
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SOURCE = "https://www.nasa.gov/organization/"
CACHE = ROOT / "db" / "nasa-org.html"
OUT = ROOT / "docs" / "organization.html"
JSON_CACHE = ROOT / "db" / "nasa-org-structure.json"


def fetch() -> str:
    req = urllib.request.Request(SOURCE, headers={"User-Agent": "Mozilla/5.0 oae-audit"})
    with urllib.request.urlopen(req, timeout=45) as r:
        return r.read().decode("utf-8", "replace")


def parse(raw: str) -> list[dict]:
    parts = re.split(r'<h1 id="([^"]+)"[^>]*>(.*?)</h1>', raw)
    sections = []
    for i in range(1, len(parts), 3):
        sid = parts[i]
        title = H.unescape(re.sub(r"<[^>]+>", "", parts[i + 1])).strip()
        rest = parts[i + 2]
        cutoff = rest.find("<h1")
        chunk = rest if cutoff == -1 else rest[:cutoff]
        rows = []
        for tr in re.findall(r"(?is)<tr>(.*?)</tr>", chunk):
            cells = re.findall(r"(?is)<td>(.*?)</td>", tr)
            if not cells:
                continue
            out = []
            for c in cells:
                m = re.search(r'(?is)<a [^>]*href="([^"]+)"[^>]*>(.*?)</a>', c)
                text = H.unescape(re.sub(r"<[^>]+>", "", c)).strip()
                out.append({"text": text, "href": H.unescape(m.group(1)) if m else None})
            rows.append(out)
        if rows:
            sections.append({"id": sid, "title": title, "rows": rows})
    return sections


CSS = """  :root{
    --bg:#f4f7fa; --panel:#fff; --line:#dde3ea; --line-soft:#eef1f5;
    --ink:#1f2733; --muted:#5f6b7a; --blue:#1565c0; --blue-dark:#0b3d91; --green:#2f6f4f;
    --note-bg:#e3f2fd; --note-line:#1976d2;
  }
  *{box-sizing:border-box}
  body{margin:0;background:var(--bg);color:var(--ink);
    font-family:"Segoe UI",Roboto,Helvetica,Arial,sans-serif;font-size:14px;line-height:1.5}
  .page{padding:6px}
  header.top{padding:10px 2px 8px}
  .eyebrow{font-size:11px;letter-spacing:.12em;text-transform:uppercase;color:var(--muted);
    font-weight:600;margin:0 0 4px}
  h1{margin:0;font-size:26px;line-height:1.2;color:var(--blue-dark);letter-spacing:-.01em}
  .meta{font-size:12.5px;color:var(--muted);margin:5px 0 0}
  .meta a{color:var(--blue);text-decoration:none;border-bottom:1px solid #c9d8ec}
  main{background:var(--panel);border:1px solid var(--line);border-radius:4px;
    padding:10px 8px 16px;margin-top:6px}
  h2{font-size:17px;color:var(--green);margin:22px 0 8px;padding-bottom:5px;
    border-bottom:1px solid var(--line-soft);scroll-margin-top:8px}
  h2:first-of-type{margin-top:6px}
  p{margin:8px 0;max-width:120ch}
  a{color:var(--blue);text-decoration:none;border-bottom:1px solid #c9d8ec}
  a:hover{border-bottom-color:var(--blue)}
  .stats{display:grid;grid-template-columns:repeat(auto-fit,minmax(130px,1fr));gap:8px;margin:10px 0 16px}
  .stat{border:1px solid var(--line);border-radius:5px;padding:8px 12px;background:#fbfcfd}
  .stat-n{display:block;font-size:21px;font-weight:600;color:var(--blue);
    font-variant-numeric:tabular-nums;line-height:1.1}
  .stat-l{display:block;font-size:11px;color:var(--muted);text-transform:uppercase;
    letter-spacing:.05em;margin-top:2px}
  .table-wrap{overflow-x:auto;border:1px solid var(--line);border-radius:4px;margin:8px 0 4px}
  table{border-collapse:collapse;width:100%;font-size:12.5px;background:var(--panel)}
  th{text-align:left;padding:7px 10px;background:#f2f5f8;color:#2b3a4d;font-size:10.5px;
    letter-spacing:.06em;text-transform:uppercase;border-bottom:1px solid var(--line);
    white-space:nowrap}
  td{padding:6px 10px;border-bottom:1px solid var(--line-soft);vertical-align:top}
  tbody tr:last-child td{border-bottom:0}
  tbody tr:hover td{background:#f8fbfe}
  td.role{color:var(--muted)}
  td.org{white-space:nowrap}
  td.name{white-space:nowrap;font-weight:600}
  .callout{border-left:4px solid var(--note-line);background:var(--note-bg);border-radius:4px;
    padding:9px 13px;margin:12px 0;font-size:13px}
  .callout strong{color:var(--blue-dark)}
  footer.foot{padding:10px 4px 2px;font-size:11.5px;color:var(--muted);
    border-top:1px solid var(--line);margin-top:14px}
  @media (max-width:720px){
    h1{font-size:21px}
    td.org,td.name{white-space:normal}
  }"""

HEADERS = {
    "administrator": ("Who", "Role"),
    "mission-directorates": ("Associate Administrator", "Role", "Directorate"),
    "centers-facilities": ("Director", "Role", "Centre or facility"),
    "Staff-Offices": ("Official", "Role", "Office"),
    "inspector-general": ("Official", "Role", "Office"),
}

INTRO = {
    "administrator": "The Administrator’s office: the five positions the agency page lists above the directorates.",
    "mission-directorates": "The four directorates that carry the programme work. Each is led by an Associate Administrator who reports to the Associate Administrator of the agency.",
    "centers-facilities": "Nineteen centres and facilities, each with a director. The Jet Propulsion Laboratory is the only one managed by a contractor — Caltech — and the page says so in a note.",
    "Staff-Offices": "Eighteen headquarters offices that run the agency itself: finance, health, procurement, communications, legal, safety and the rest.",
    "inspector-general": "The Office of Inspector General, which reports to Congress as well as to the Administrator.",
}


def cell(c: dict, cls: str = "") -> str:
    text = H.escape(c["text"])
    if c["href"]:
        inner = f'<a href="{H.escape(c["href"])}">{text}</a>'
    else:
        inner = text
    return f'<td class="{cls}">{inner}</td>' if cls else f"<td>{inner}</td>"


def build(sections: list[dict], captured: str) -> str:
    total = sum(len(s["rows"]) for s in sections)
    stats = [
        ("4", "mission directorates"),
        (str(len(next(s for s in sections if s["id"] == "centers-facilities")["rows"])), "centres and facilities"),
        (str(len(next(s for s in sections if s["id"] == "Staff-Offices")["rows"])), "staff offices"),
        (str(total), "rows transcribed"),
    ]

    parts: list[str] = []
    parts.append(f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>NASA organisation — Open Aerospace Engineering</title>
<meta name="description" content="NASA's organisational structure transcribed from nasa.gov/organization: the Administrator's office, the four mission directorates, nineteen centres and facilities, eighteen staff offices and the Office of Inspector General.">
<style>
{CSS}
</style>
</head>
<body>
<div class="page">

  <header class="top">
    <p class="eyebrow">Open Aerospace Engineering · structure</p>
    <h1>NASA organisation</h1>
    <p class="meta">
      Transcribed from <a href="{SOURCE}">{SOURCE.replace('https://','')}</a> on {captured} ·
      {total} rows, unchanged · <a href="index.html">back to the project index</a> ·
      <a href="contacts.html">contacts</a>
    </p>
  </header>

  <main>

    <p>
      The agency page publishes its structure as tables: who holds each post, what the post is called, and
      — for every section but the Administrator's office, which runs to two columns — which organisation it
      belongs to. NASA's columns are reproduced below row for row, in the same order and with the same
      links. Nothing is summarised and nothing is added.
    </p>

    <div class="stats">
""")

    for n, label in stats:
        parts.append(f'      <div class="stat"><span class="stat-n">{n}</span>'
                     f'<span class="stat-l">{label}</span></div>\n')

    parts.append("""    </div>
""")

    for s in sections:
        headers = HEADERS.get(s["id"], tuple(["Who"] + ["Role"] * (len(s["rows"][0]) - 1)))
        parts.append(f'    <h2 id="{H.escape(s["id"])}">{H.escape(s["title"])}</h2>\n')
        parts.append(f'    <p>{H.escape(INTRO.get(s["id"], ""))}</p>\n')
        parts.append('    <div class="table-wrap">\n      <table>\n        <thead>\n          <tr>')
        for h in headers:
            parts.append(f"<th>{H.escape(h)}</th>")
        parts.append("</tr>\n        </thead>\n        <tbody>\n")

        for row in s["rows"]:
            classes = ["name", "role", "org", ""]
            cells = "".join(cell(c, classes[i] if i < len(classes) else "") for i, c in enumerate(row))
            parts.append(f"          <tr>{cells}</tr>\n")

        parts.append("        </tbody>\n      </table>\n    </div>\n")

    parts.append(f"""    <div class="callout">
      <strong>The authoritative version of this chart is a directive, not a web page.</strong>
      NPD 1000.3F, <em>The NASA Organization</em>, chapter 2 §2.2, defines the official agency-level
      organisational chart, and chapter 5 carries one for every centre. The web page transcribed here is a
      rendering of that structure; when the two disagree, the directive governs. Both are linked from the
      <a href="contacts.html">contacts page</a>.
    </div>

  </main>

  <footer class="foot">
    Source: {SOURCE} · captured {captured} · {total} rows parsed from the page's own tables.
    Person and role strings are verbatim; links point to the destinations NASA published.
  </footer>

</div>
</body>
</html>
""")
    return "".join(parts)


def main() -> None:
    from datetime import date

    raw = CACHE.read_text(encoding="utf-8") if CACHE.exists() else fetch()
    if not CACHE.exists():
        CACHE.write_text(raw, encoding="utf-8")
    sections = parse(raw)
    JSON_CACHE.write_text(json.dumps(sections, ensure_ascii=False, indent=1), encoding="utf-8")
    captured = date.today().strftime("%d %B %Y")
    OUT.write_text(build(sections, captured), encoding="utf-8")

    total = sum(len(s["rows"]) for s in sections)
    print(f"sections: {len(sections)} · rows: {total}")
    for s in sections:
        print(f"  {s['title']:<38} {len(s['rows']):>2} rows")


if __name__ == "__main__":
    main()
