"""Render a Markdown report to a self-contained HTML page in the docs theme.

This is a faithful converter, not a redesign: the Markdown stays the source of
truth and this page is what it looks like as a document. It exists so the full
report can be read in a browser without a Markdown viewer.

Usage:  python tools/render_markdown_report.py
Reads:  docs/contribution-targets.md
Writes: docs/contribution-targets-report.html
"""

from __future__ import annotations

import re
from pathlib import Path

import markdown

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"
SRC = DOCS / "contribution-targets.md"
OUT = DOCS / "contribution-targets-report.html"

# A table taller than this gets a pinned header; below it, sticky is noise.
STICKY_AFTER_ROWS = 40

CSS = """
  :root{
    --bg:#fafbfc; --panel:#fff; --line:#e0e0e0; --line-soft:#eef1f4; --text:#23272f;
    --muted:#5f6b7a; --blue:#1565c0; --blue-dark:#0d47a1; --green:#2e7d32;
    --purple:#7b1fa2; --note-bg:#e3f2fd; --note-line:#1976d2;
  }
  *{box-sizing:border-box}
  html,body{margin:0;padding:0}
  body{
    background:var(--bg);color:var(--text);
    font-family:'Segoe UI',Arial,sans-serif;font-size:15.5px;line-height:1.6;
  }
  .page{margin:0;padding:6px}
  .topbar{
    display:flex;justify-content:space-between;align-items:baseline;gap:14px;flex-wrap:wrap;
    padding:8px 4px 10px;border-bottom:1px solid var(--line);margin-bottom:8px;
  }
  .eyebrow{
    font-size:11px;letter-spacing:.12em;text-transform:uppercase;
    color:var(--muted);font-weight:700;margin:0;
  }
  .topbar .meta{margin:0;color:var(--muted);font-size:12.5px}
  .topbar a{color:var(--blue);text-decoration:none;border-bottom:1px solid #cfe0f5}
  main{
    background:var(--panel);border:1px solid var(--line);border-radius:4px;
    padding:12px 16px 18px;
  }
  .doc{max-width:1400px}
  h1{
    color:var(--blue);font-size:clamp(24px,2.5vw,31px);line-height:1.16;
    letter-spacing:-.01em;margin:4px 0 10px;
  }
  h2{
    color:var(--green);font-size:19.5px;line-height:1.28;margin:26px 0 8px;
    padding-bottom:4px;border-bottom:1px solid var(--line-soft);
  }
  h3{color:var(--purple);font-size:15.5px;margin:18px 0 5px}
  p{margin:0 0 10px}
  strong{color:#11151b}
  em{color:#3b4552}
  a{color:var(--blue)}
  ul,ol{margin:0 0 12px;padding-left:22px}
  li{margin:0 0 6px}
  hr{border:0;border-top:1px solid var(--line-soft);margin:20px 0}
  blockquote{
    margin:14px 0;padding:11px 16px;border-left:4px solid var(--note-line);
    background:var(--note-bg);border-radius:5px;color:#1c3242;
  }
  blockquote p:last-child{margin:0}
  code{
    padding:1px 4px;border:1px solid #e6e9ed;border-radius:3px;background:#f3f5f7;
    color:var(--blue-dark);font-family:Consolas,'Courier New',monospace;font-size:.88em;
  }
  pre{margin:12px 0 14px;padding:12px 14px;background:#1e242c;color:#e8eef5;border-radius:5px;overflow-x:auto}
  pre code{background:transparent;border:0;padding:0;color:inherit;font-size:12.5px;font-family:Consolas,'Courier New',monospace}
  /* tables: the report is mostly tables, so they get the tight treatment */
  .tw{width:100%;max-width:100%;overflow-x:auto;margin:10px 0 16px;border:1px solid var(--line);border-radius:4px}
  .tw.fluid{overflow:visible}
  table{width:100%;border-collapse:collapse;font-size:12.5px;background:var(--panel)}
  th{
    padding:5px 8px;background:#f2f5f8;color:var(--blue);font-size:11px;font-weight:700;
    text-align:left;white-space:nowrap;border-bottom:1px solid #d7dde3;
    letter-spacing:.02em;text-transform:uppercase;
  }
  td{padding:4px 8px;border-top:1px solid var(--line-soft);vertical-align:top}
  tbody tr:nth-child(even){background:#fcfdfe}
  tbody tr:hover{background:#f2f8ff}
  /* separate borders: with border-collapse the pinned cell leaks the row
     scrolling underneath it through the shared border */
  .tw.fluid table{border-collapse:separate;border-spacing:0}
  .tw.fluid thead th{
    position:sticky;top:0;z-index:3;background:#f2f5f8;
    box-shadow:inset 0 -1px 0 #d7dde3,0 1px 0 #d7dde3;
  }
  td:first-child{font-variant-numeric:tabular-nums}
  /* the contents block, built from the toc extension */
  .toc{
    border:1px solid var(--line);border-radius:4px;background:#fbfcfd;
    padding:10px 14px;margin:0 0 18px;
  }
  .toc summary{cursor:pointer;font-weight:700;font-size:13px;color:var(--blue);list-style:none}
  .toc summary::-webkit-details-marker{display:none}
  .toc summary::before{content:"+ ";font-weight:700}
  .toc[open] summary::before{content:"– "}
  .toc ul{margin:8px 0 0;padding-left:18px;columns:2;column-gap:34px}
  .toc li{margin:0 0 4px;font-size:13px;break-inside:avoid}
  .toc a{text-decoration:none;color:#2b3a4a}
  .toc a:hover{color:var(--blue);text-decoration:underline}
  footer.foot{padding:10px 4px 2px;margin-top:10px;border-top:1px solid var(--line);color:var(--muted);font-size:12px}
  footer.foot a{color:var(--blue);text-decoration:none}
  @media (max-width:1150px){
    .tw.fluid{overflow-x:auto}
    .tw.fluid thead th{position:static}
    .toc ul{columns:1}
  }
  @media (max-width:640px){
    .page{padding:3px}
    main{padding:10px 9px 14px}
  }
  @media print{
    body{background:#fff}
    .page{padding:0}
    main{border:0;padding:0}
    .tw,.tw.fluid{overflow:visible}
    .tw.fluid thead th{position:static}
    pre{background:#f6f8fa;color:#23272f;border:1px solid var(--line)}
    .toc{display:none}
  }
"""


def retarget_links(html: str) -> str:
    """Point .md links at an HTML twin when one exists next to the source."""

    def swap(match: re.Match[str]) -> str:
        href = match.group(1)
        if href.startswith(("http", "#", "mailto")):
            return match.group(0)
        base, _, frag = href.partition("#")
        if not base.endswith(".md"):
            return match.group(0)
        twin = (SRC.parent / base).with_suffix(".html")
        if twin.exists():
            return f'href="{base[:-3]}.html{("#" + frag) if frag else ""}"'
        return match.group(0)

    return re.sub(r'href="([^"]+)"', swap, html)


def wrap_tables(html: str) -> str:
    """Give every table a scroll wrapper; pin the head only on long tables.

    A sticky cell needs a scroll container that is the viewport, so the long
    tables must not sit inside an overflow box - that is the same trap the
    summary page fell into.
    """

    def wrap(match: re.Match[str]) -> str:
        block = match.group(0)
        rows = block.count("<tr")
        if rows - 1 >= STICKY_AFTER_ROWS:  # minus the header row
            return f'<div class="tw fluid">{block}</div>'
        return f'<div class="tw">{block}</div>'

    return re.sub(r"<table>.*?</table>", wrap, html, flags=re.S)


def count_cells(html: str) -> tuple[int, int, int]:
    return (
        len(re.findall(r"<table>", html)),
        len(re.findall(r"<tr>", html)),
        len(re.findall(r"<thead>", html)),
    )


def main() -> int:
    source = SRC.read_text(encoding="utf-8")

    md = markdown.Markdown(
        extensions=["tables", "toc", "sane_lists", "attr_list"],
        extension_configs={"toc": {"permalink": False, "toc_depth": "2-3"}},
    )
    body = md.convert(source)
    toc = md.toc

    body = retarget_links(body)
    body = wrap_tables(body)

    tables, rows, heads = count_cells(body)
    # the report's own H1 becomes the page title, so drop the duplicate heading
    body = re.sub(r"<h1[^>]*>.*?</h1>\s*", "", body, count=1, flags=re.S)

    title = re.search(r"^#\s+(.+)$", source, re.M)
    heading = title.group(1).strip() if title else "Contribution targets"

    doc = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{heading}</title>
<meta name="description" content="Full report: the 209 recently active NASA repositories ranked by the probability that an outside pull request is reviewed, with the measured cohort read page by page.">
<style>{CSS}</style>
</head>
<body>
<div class="page">

  <div class="topbar">
    <p class="eyebrow">Open Aerospace Engineering · contribution analysis · full report</p>
    <p class="meta">
      29 November 2026 · 209 candidates · 15 measured ·
      source <a href="contribution-targets.md">contribution-targets.md</a> ·
      <a href="contribution-targets.html">ranked table view</a> ·
      <a href="../AI_CONTEXT.md">AI_CONTEXT.md</a>
    </p>
  </div>

  <main>
    <div class="doc">
      <h1>{heading}</h1>

      <details class="toc">
        <summary>Contents</summary>
        {toc}
      </details>

{body}
    </div>
  </main>

  <footer class="foot">
    Rendered from <code>docs/contribution-targets.md</code> by
    <code>tools/render_markdown_report.py</code> — the Markdown remains the source of truth.
    Relative links to <code>.md</code> files open the Markdown source.
  </footer>
</div>
</body>
</html>
"""

    OUT.write_text(doc, encoding="utf-8")
    print(f"headings (toc) : {toc.count('<li>')}")
    print(f"tables         : {tables} ({heads} heads)")
    print(f"rows           : {rows}")
    print(f"bytes          : {len(doc.encode('utf-8')):,}")
    print(f"wrote          : {OUT.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
