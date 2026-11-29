"""Insert a description row under each verified source, and switch the
traceability tints from nth-child (positional) to semantic group classes."""

import re
from pathlib import Path

PAGE = Path("docs/index.html")

GROUPS = {1: "g-spacex", 2: "g-spacex", 3: "g-spacex", 4: "g-spacex", 5: "g-spacex",
          6: "g-nasa-docs", 7: "g-nasa-docs", 8: "g-nasa-docs",
          9: "g-nasa-data", 10: "g-nasa-data",
          11: "g-community", 12: "g-esa", 13: "g-jpl"}

DESC = {
1: ("Official corporate channel and the entry point for every other SpaceX reference used in this "
    "repository: vehicle overviews, mission pages and program announcements, with the customer-facing "
    "user guides published on SpaceX-controlled hosts (see S4 and S5). Classified OFFICIAL and published "
    "under site terms of use with no open-content license, so pages are summarized and cited by URL rather "
    "than mirrored; imagery and tables are never redistributed."),

2: ("Official service channel for the Starlink constellation: coverage and availability information, "
    "terminal products, support material and published performance context. It is used here for "
    "ground-segment and service-level context only, never as a source of orbital data &mdash; element sets "
    "come from CelesTrak. Classified OFFICIAL under site terms. Coverage, pricing and service "
    "specifications change frequently, so any figure taken from these pages must carry an explicit "
    "&ldquo;as of&rdquo; date."),

3: ("Frequently mistaken for a corporate organization. The GitHub API reports this account as type "
    "&ldquo;User&rdquo;, display name &ldquo;Michael Williams&rdquo;, created on 2010-08-30, holding 26 "
    "public repositories whose subjects (Minecraft server tooling, pfSense documentation, CentOS kernel "
    "sources, Terraform providers) have no relation to aerospace engineering. No official SpaceX GitHub "
    "organization was verified. Classified COMMUNITY and kept in this register only as documented "
    "correction C1, so the assumption is not repeated."),

4: ("Customer-facing engineering document and the authoritative public reference for vehicle-level "
    "statements about Falcon 9 and Falcon Heavy: payload interfaces, mechanical and thermal environments, "
    "fairing envelope, payload mass and volume accommodations, and the mission integration flow. Published "
    "as a PDF, edition dated 2025-05-09. No redistribution license is stated, so it is cited and summarized "
    "only; tables are not reproduced wholesale and the file is never mirrored in this repository."),

5: ("Companion document for the smallsat rideshare program, describing plate configurations (quarter, half, "
    "full and full XL volume, with an included mass tier per port), payload accommodations, spacecraft data "
    "package requirements and launch-site processing. Discovered through the official rideshare page, which "
    "links it directly. Public PDF with no stated redistribution license: cite it, reference the relevant "
    "section, and never redistribute the file or reproduce its tables verbatim."),

6: ("Official NASA organization hosting public repositories for flight software, engineering tools, data "
    "clients and visualization frameworks. The organization page reported 636 public repositories at "
    "verification time. Licenses vary per repository and are frequently misdetected by tooling &mdash; "
    "nasa/openmct, for example, is Apache-2.0 according to its LICENSE.md while GitHub reports NOASSERTION. "
    "Always open the license file and record the SPDX identifier before adopting any code."),

7: ("Catalog of NASA-developed software available at no cost, organized by center and technical category. "
    "Access is governed by release type rather than by a single license: General Public, Open Source, U.S. "
    "Release Only, U.S. and Foreign, and U.S. Government Purpose. Requests route to the responsible Center "
    "Software Release Authority, typically within five business days, and certain codes are available for "
    "licensing only. Only &ldquo;Open Source Release&rdquo; maps to the OSS class used in this repository."),

8: ("Primary archive for NASA and NACA technical literature: reports, conference papers, journal articles "
    "and theses spanning propulsion, structures, thermal analysis, guidance and mission design. Documents "
    "are publicly readable, but redistribution rights vary per item, so this repository cites document "
    "identifiers and URLs instead of mirroring files. It is the preferred literature source for the "
    "discipline pages under 03-SPACE-ENGINEERING whenever a first-party agency report exists."),

9: ("Key-based access to NASA data services. A developer key is required for sustained use: verified limits "
    "are 1,000 requests per hour per key, while the shared DEMO_KEY allows 30 requests per hour and 50 per "
    "day per IP address, with remaining quota exposed in X-RateLimit headers. The surface is not stable: "
    "APOD migrated to a WordPress endpoint on 2026-09-10 with the legacy API archived on 2026-12-01, and the "
    "Earth and Mars Rover APIs were archived. Adapters and a deprecation watch are mandatory."),

10: ("Non-profit source of public orbital data: GP and SupGP element sets, SATCAT object metadata, SOCRATES "
     "conjunction reports, Earth orientation parameters, space-weather files and GPS almanacs. Use is "
     "governed by the CelesTrak Usage Policy (authored 2026-05-15, updated 2026-11-16): prefer CSV over "
     "JSON, request compression, download once per update cycle, and stop immediately on any non-200 "
     "response. Five-digit catalog numbers were exhausted on 2026-07-11, so six-digit objects cannot be "
     "published in TLE format."),

11: ("Community-maintained REST API exposing public launch, rocket, core, capsule, Starlink, launchpad and "
     "landing-pad data, with an OpenAPI specification and a list of client libraries. Licensed Apache-2.0, "
     "which permits reuse subject to attribution and NOTICE obligations. It is not an official SpaceX API "
     "and its maintenance is best-effort: about 10.9k stars and a last push on 2024-08-17 at verification "
     "time. Cache responses and never present its output as first-party data."),

12: ("European intergovernmental agency: mission and launcher documentation, science and Earth-observation "
     "material, plus portals for open data and open-source software. Used here as a comparative source for "
     "launcher and mission architecture and for European institutional context. Licensing is "
     "product-specific &mdash; data products and software each carry their own terms and open-data "
     "programmes differ by catalogue &mdash; so a blanket &ldquo;ESA data is open&rdquo; assumption is "
     "rejected: record the license of the specific product."),

13: ("NASA center responsible for deep-space robotic missions, the Deep Space Network and near-Earth "
     "asteroid tracking. Relevant for mission context, navigation and tracking references, and as a route "
     "to asteroid close-approach information. Operational quirk worth recording: the host rejects HEAD "
     "requests from non-browser clients with HTTP 403, so availability must be verified with GET. Imagery "
     "licensing varies per asset and must be checked individually rather than assumed."),
}

text = PAGE.read_text(encoding="utf-8")
original = text

# ---------- 1. CSS: drop positional tints, add semantic groups + description rows ----------
before = len(re.findall(r"(?m)^  \.traceability tbody tr:nth-child\(.+$", text))
text = re.sub(r"(?m)^  \.traceability tbody tr:nth-child\(.+?\n", "", text)
after = len(re.findall(r"(?m)^  \.traceability tbody tr:nth-child\(.+$", text))
assert before == 12, f"expected 12 positional rules, found {before}"
assert after == 0, "positional rules not fully removed"

GROUPS_CSS = """
  /* Group tints keyed to source families (explicit classes, so inserted rows keep the mapping) */
  .traceability tbody tr.g-spacex td{background:#eef8ff}
  .traceability tbody tr.g-spacex .req-id{color:#1b5e20;background:#dcedc8;border-left:5px solid var(--green)}
  .traceability tbody tr.g-nasa-docs td{background:#f3f0ff}
  .traceability tbody tr.g-nasa-docs .req-id{color:#4527a0;background:#e8eaf6;border-left:5px solid #5e35b1}
  .traceability tbody tr.g-nasa-data td{background:#fff5e6}
  .traceability tbody tr.g-nasa-data .req-id{color:#e65100;background:#fff3e0;border-left:5px solid var(--orange)}
  .traceability tbody tr.g-community td{background:#fffde7}
  .traceability tbody tr.g-community .req-id{color:#795548;background:#fff8e1;border-left:5px solid #f9a825}
  .traceability tbody tr.g-esa td{background:#e0f7fa}
  .traceability tbody tr.g-esa .req-id{color:#006064;background:#e0f7fa;border-left:5px solid #00838f}
  .traceability tbody tr.g-jpl td{background:#fce4ec}
  .traceability tbody tr.g-jpl .req-id{color:#880e4f;background:#fce4ec;border-left:5px solid #c2185b}

  /* Description row: one colspan cell under each register entry */
  .traceability tbody tr.desc td,
  .traceability tbody tr.desc td:first-child{
    padding:9px 14px 11px;border-left:0;border-top:0;background:#fbfdff;
    color:#455a64;font-size:.9em;line-height:1.55;
  }
  .traceability tbody tr.desc td::before{content:none}
  .traceability tbody tr.desc strong{color:var(--blue-dark)}
  .traceability tbody tr.desc em{color:#546e7a}
"""

marker = "  /* ---------- Cards, grids ---------- */"
assert marker in text, "CSS marker missing"
text = text.replace(marker, GROUPS_CSS.strip("\n") + "\n\n" + marker, 1)

# ---------- 2. Table: tag rows by group and append the description row ----------
def rebuild(match: re.Match) -> str:
    row, sid = match.group(0), int(match.group(1))
    row = row.replace("<tr>", f'<tr class="{GROUPS[sid]}">', 1)
    return (row
            + f'\n            <tr class="desc"><td colspan="5">{DESC[sid]}</td></tr>')

pattern = re.compile(r'<tr><td class="num req-id">S(\d+)</td>.*?</tr>', re.S)
text, n = pattern.subn(rebuild, text)
assert n == 13, f"expected 13 source rows, rewrote {n}"

PAGE.write_text(text, encoding="utf-8")

# ---------- 3. Report ----------
for sid in sorted(DESC):
    raw = DESC[sid]
    plain = re.sub(r"&\w+;", "'", raw)
    flag = "OK " if len(plain) >= 300 else "SHORT"
    print(f"S{sid:<2} {flag} {len(plain):>4} chars")
print(f"\nrows rewritten: {n} · file {len(text)} chars (was {len(original)})")
