# SOURCES.md — Verified External Resources, Licenses and Verification Log

> Owns: the authoritative record of external sources, their class, license/terms, verification method and date.
> Anything cited anywhere in this repository must be registered here.
> Related: classification rules in [`AI_CONTEXT.md`](AI_CONTEXT.md) §3; acquisition rules in §6.4.

**Verification cycle:** 2026-11-28 (baseline). **Method:** HTTP request with redirects and a browser user agent; `HEAD` first, `GET` fallback when a host rejects `HEAD`. Status recorded as observed.

---

## 1. Verification log

| ID | Host | Method | HTTP result | Date | Note |
| --- | --- | --- | --- | --- | --- |
| S1 | `www.spacex.com` | HEAD | 200 | 2026-11-28 | — |
| S2 | `www.starlink.com` | HEAD | 200 | 2026-11-28 | — |
| S3 | `github.com/SpaceX` | HEAD + GitHub API `/users/SpaceX` | 200 / API 200 | 2026-11-28 | Account type `User`, name "Michael Williams", created 2010-08-30, 26 public repos — **not SpaceX** |
| S4 | `content.spacex.com` (Falcon guide PDF) | HEAD | 200 | 2026-11-28 | Edition filename `falcon-users-guide-2025-05-09.pdf` |
| S5 | `storage.googleapis.com` (Rideshare guide PDF) | GET (link discovered on `spacex.com/rideshare`) | 200 | 2026-11-28 | Linked from the official rideshare page |
| S6 | `github.com/nasa` | HEAD + API `/orgs/nasa` | 200 | 2026-11-28 | 636 public repositories |
| S7 | `software.nasa.gov` | GET | 200 | 2026-11-28 | FAQ documents release types |
| S8 | `ntrs.nasa.gov` | HEAD | 200 | 2026-11-28 | — |
| S9 | `api.nasa.gov` | GET | 200 | 2026-11-28 | Rate limits and endpoint migrations captured |
| S10 | `celestrak.org` + `/usage-policy.php` | GET | 200 | 2026-11-28 | Usage policy updated 2026-11-16 |
| S11 | `github.com/r-spacex/SpaceX-API` | API `/repos` | 200 | 2026-11-28 | License `Apache-2.0`, ~10,918 stars, `pushed_at` 2024-08-17 |
| S12 | `www.esa.int` | HEAD | 200 | 2026-11-28 | — |
| S13 | `www.jpl.nasa.gov` | HEAD 403 → GET 200 | 200 via GET | 2026-11-28 | Host blocks `HEAD` for non-browser clients; content verified via GET |

---

## 2. Primary sources — full records

### S1 — SpaceX corporate site

| Field | Value |
| --- | --- |
| Name | SpaceX (Space Exploration Technologies Corp.) official website |
| Description | Company and program information: vehicles, missions, updates. |
| Status | Official (`OFFICIAL`) |
| URL | <https://www.spacex.com/> |
| Technical relevance | Primary narrative and mission context for `01-SPACEX/`; entry point to published user guides. |
| Available documentation | Web pages, mission pages, linked PDFs (user guides). |
| License / terms | Site terms of use; no open-content license. No redistribution rights granted. |
| Handling | Cite and summarize. Never mirror pages or images. |
| Verification | `[VERIFIED: 2026-11-28]` — HTTP 200 |

### S2 — Starlink

| Field | Value |
| --- | --- |
| Name | Starlink official site |
| Description | Consumer/enterprise service information: coverage, terminals, performance context. |
| Status | Official (`OFFICIAL`) |
| URL | <https://www.starlink.com/> |
| Technical relevance | Ground-segment and service context for `01-SPACEX/starlink/` and `04-SATELLITES/ground-segment/`. |
| Available documentation | Product pages, support/help center, coverage map. |
| License / terms | Site terms; no open license. |
| Handling | Cite claims with an "as of" date; service specs change frequently. |
| Verification | `[VERIFIED: 2026-11-28]` — HTTP 200 |

### S3 — `github.com/SpaceX` (reclassified: NOT an official source)

| Field | Value |
| --- | --- |
| Name | GitHub account `SpaceX` |
| Description | **Personal GitHub user account**, not a SpaceX corporate organization. |
| Status | `COMMUNITY` — **must not be cited as official SpaceX material** |
| URL | <https://github.com/SpaceX> |
| Evidence | GitHub API reports `type: User`, `name: "Michael Williams"`, `created_at: 2010-08-30`, 26 public repositories whose topics (Minecraft server tooling, pfSense docs, CentOS kernel sources, Terraform providers) are unrelated to aerospace. |
| Technical relevance | None for aerospace engineering. Retained in this registry as a documented correction so the mistake is not repeated. |
| Available documentation | n/a |
| License / terms | Per-repository; irrelevant to this project. |
| Verification | `[VERIFIED: 2026-11-28]` — see correction C1 |

### S4 — Falcon Payload User's Guide

| Field | Value |
| --- | --- |
| Name | Falcon Payload User's Guide (PDF, edition dated 2025-05-09) |
| Description | Customer-facing engineering document covering Falcon 9 / Falcon Heavy payload interfaces, environments, accommodations and mission integration. |
| Status | Official (`DOCS`) |
| URL | <https://content.spacex.com/cms-assets/assets/falcon-users-guide-2025-05-09.pdf> |
| Technical relevance | The authoritative public reference for vehicle-level statements in `01-SPACEX/falcon-9/` and `01-SPACEX/falcon-heavy/`: fairing envelope, payload mass/volume, environments, integration. |
| Available documentation | Complete PDF. |
| License / terms | Publicly downloadable; **no redistribution license stated** → cite, quote sparingly, do not mirror the file or reproduce tables wholesale. |
| Handling | Link to the current edition; when the filename changes, update this record and note the superseded edition. |
| Verification | `[VERIFIED: 2026-11-28]` — HTTP 200 |

### S5 — Rideshare Payload User's Guide

| Field | Value |
| --- | --- |
| Name | Rideshare Payload User's Guide (PDF) |
| Description | Smallsat rideshare program documentation: plate configurations, payload accommodations, mission integration. |
| Status | Official (`DOCS`) |
| URL | <https://storage.googleapis.com/rideshare-static/Rideshare_Payload_Users_Guide.pdf> |
| Discovery | Linked from <https://www.spacex.com/rideshare> (verified 2026-11-28). |
| Technical relevance | Reference for smallsat/secondary-payload engineering in `01-SPACEX/missions-and-operations/`. |
| Available documentation | Complete PDF; a companion "cake topper" guide is also linked from the rideshare page. |
| License / terms | Public PDF; no redistribution license stated. |
| Verification | `[VERIFIED: 2026-11-28]` — HTTP 200 |

### S6 — NASA GitHub organization

| Field | Value |
| --- | --- |
| Name | NASA on GitHub |
| Description | Official NASA organization hosting 636 public repositories: flight software, tools, data clients, visualizations. |
| Status | `OSS` — but **license varies per repository** |
| URL | <https://github.com/nasa> |
| Technical relevance | Source of reusable aerospace software: visualization (Open MCT, Apache-2.0), data clients, engineering tools. |
| Available documentation | Per-repository READMEs, wikis, release notes. |
| License / terms | Mixed. Examples verified: `nasa/openmct` → Apache-2.0 (per `LICENSE.md`, GitHub reports "NOASSERTION"). Always open the license file. |
| Handling | Record the SPDX identifier per repository before use; do not assume a NASA-wide license. |
| Verification | `[VERIFIED: 2026-11-28]` — HTTP 200; API confirms 636 repos |
| Detail page | [`docs/sources/s6-nasa-github.html`](docs/sources/s6-nasa-github.html) — repository inventory, license analysis, adoption checklist |

### S7 — NASA Software Catalog

| Field | Value |
| --- | --- |
| Name | NASA Software Catalog (`software.nasa.gov`) |
| Description | Catalog of NASA-developed codes available at no cost, with release types and usage agreements. |
| Status | Official (`OFFICIAL`) |
| URL | <https://software.nasa.gov/> |
| Technical relevance | Access path to legal use of NASA codes in aeronautics, propulsion, structures, autonomy and mission operations. |
| Available documentation | Catalog entries, FAQ, downloadable catalog PDF (2025–26 edition linked from the site). |
| License / terms | Not a single license. Release types: General Public Release, Open Source Release, U.S. Release Only, U.S. and Foreign Release, U.S. Government Purpose Release. Some codes are available for licensing only. |
| Handling | Record the release type per code; "Open Source Release" is the only type that maps to `OSS`. |
| Verification | `[VERIFIED: 2026-11-28]` — HTTP 200 |

### S8 — NASA Technical Reports Server (NTRS)

| Field | Value |
| --- | --- |
| Name | NTRS |
| Description | Archive of NASA and NACA technical reports, conference papers, journal articles, theses. |
| Status | `DOCS` |
| URL | <https://ntrs.nasa.gov/> |
| Technical relevance | Primary literature for propulsion, structures, thermal, GNC, mission design. |
| Available documentation | Search interface; full text where publicly released. |
| License / terms | Public reading; redistribution rights vary per document. |
| Handling | Cite document ID + URL; do not redistribute PDFs. |
| Verification | `[VERIFIED: 2026-11-28]` — HTTP 200 |

### S9 — NASA Open APIs

| Field | Value |
| --- | --- |
| Name | `api.nasa.gov` |
| Description | Key-based REST APIs for NASA data: NeoWs (near-Earth objects), DONKI (space weather), imagery, Earth data. |
| Status | `DATA` |
| URL | <https://api.nasa.gov/> |
| Technical relevance | Space-weather context for orbital/thermal analysis; near-Earth object data; imagery for education. |
| Available documentation | Interactive docs, example queries, response samples. |
| License / terms | API terms; developer key required for sustained use. Limits verified: 1,000 requests/hour per key; `DEMO_KEY` limited to 30 requests/hour and 50 requests/day per IP. |
| Endpoint changes verified 2026-11-28 | APOD migrated to a WordPress endpoint on 2026-09-10 (legacy API archived 2026-12-01); Earth API archived in favor of Earthdata GIBS; Mars Rover API archived. |
| Handling | Never hard-code legacy endpoints; add deprecation watch entries when integrating. |
| Verification | `[VERIFIED: 2026-11-28]` — HTTP 200 |

### S10 — CelesTrak

| Field | Value |
| --- | --- |
| Name | CelesTrak (501(c)(3) non-profit) |
| Description | Public source of GP/SupGP orbital element sets, SATCAT, SOCRATES conjunction reports, Earth orientation parameters and space-weather data. |
| Status | `DATA` |
| URL | <https://celestrak.org/> · Usage policy: <https://celestrak.org/usage-policy.php> |
| Technical relevance | Core feed for `04-SATELLITES/tracking-and-orbits/` and Project 02 (Starlink tracker). |
| Available documentation | Format documentation (GP and SupGP), tutorials, SATCAT format, SOCRATES format, `jsonDir` freshness endpoints. |
| License / terms | CelesTrak Usage Policy (authored 2026-05-15, updated 2026-11-16). Not an open-content license; behavioral obligations apply. |
| Key policy constraints | Use documented query forms only; prefer `FORMAT=csv` (JSON ≈ 3× larger); GP updates every 2 h — download once per cycle; request gzip/brotli; EOP daily (use `EOP-Last5Years`); space weather every 3 h (use `SW-Last5Years`); `jsonDir` endpoints at most once per hour; **stop immediately on any non-200** (301 = wrong/legacy URL, 403 = policy enforcement, 404 = legacy URL or `FORMAT=tle`, 5xx = server stress, wait ≥15 min); repeated violations may lead to IP blocking. |
| Critical format change | 5-digit catalog numbers were exhausted on **2026-07-11**; the official SATCAT is above 101521. New objects carry 6-digit numbers and **GP data for them cannot be delivered in TLE format** — use CSV/JSON. |
| Handling | Cache locally, record retrieval timestamps, expose freshness to consumers. |
| Verification | `[VERIFIED: 2026-11-28]` — HTTP 200 |

### S11 — SpaceX-API (community)

| Field | Value |
| --- | --- |
| Name | `r-spacex/SpaceX-API` |
| Description | Community-maintained open-source REST API exposing public SpaceX launch, rocket, core, capsule, Starlink, launchpad and landing-pad data. |
| Status | `COMMUNITY` + `OSS` — **not an official SpaceX API** |
| URL | <https://github.com/r-spacex/SpaceX-API> |
| Technical relevance | Practical, structured access to historical launch data for dashboards and analytics. |
| Available documentation | OpenAPI specification, client list, endpoint docs. |
| License / terms | **Apache-2.0** (GitHub API `license.spdx_id`, verified 2026-11-28). Attribution and NOTICE obligations apply. |
| Maintenance signal | ~10,918 stars; `pushed_at` 2024-08-17 at verification time. Treat availability as best-effort; cache responses. |
| Handling | Never present as official SpaceX data; state "community API over public data". |
| Verification | `[VERIFIED: 2026-11-28]` — GitHub API 200 |

### S12 — European Space Agency

| Field | Value |
| --- | --- |
| Name | ESA |
| Description | European missions, launchers, science and Earth observation; open data and software portals. |
| Status | Official (`OFFICIAL`) |
| URL | <https://www.esa.int/> |
| Technical relevance | Comparative launcher and mission material; Earth-observation datasets; European flight-dynamics ecosystem (e.g., Orekit is European-developed). |
| Available documentation | Mission pages, publications, linked data portals. |
| License / terms | Site terms; separate licenses apply to ESA data products and software (per product). |
| Handling | Record the specific product license, never a blanket "ESA data is open". |
| Verification | `[VERIFIED: 2026-11-28]` — HTTP 200 |

### S13 — NASA/JPL

| Field | Value |
| --- | --- |
| Name | Jet Propulsion Laboratory |
| Description | NASA center for deep-space robotic missions, the Deep Space Network and asteroid tracking. |
| Status | Official (`OFFICIAL`) |
| URL | <https://www.jpl.nasa.gov/> |
| Technical relevance | Deep-space mission context, robotics, navigation and tracking references. |
| Available documentation | Mission pages, news, links to data portals (e.g., asteroid watch, DSN now). |
| License / terms | Site terms; imagery licensing varies — check per asset. |
| Handling | Note that `HEAD` requests return 403; verify with `GET`. |
| Verification | `[VERIFIED: 2026-11-28]` — HTTP 200 via GET |

---

## 3. Open-source components — license records

| Component | Status | URL | License (SPDX) | Verification | Notes |
| --- | --- | --- | --- | --- | --- |
| Orekit | `OSS` | <https://github.com/CS-SI/Orekit> | Apache-2.0 | `[VERIFIED: 2026-11-28]` | Actively maintained; Java flight-dynamics library. |
| OpenRocket | `OSS` | <https://github.com/openrocket/openrocket> | GPL-3.0-or-later | `[VERIFIED: 2026-11-28]` | Confirmed from `LICENSE.TXT` ("GNU General Public License … version 3 … or any later version"); GitHub reports "Other". Default branch `unstable`. Copyleft: use as an external tool, not linked into permissive modules. |
| NASA Open MCT | `OSS` | <https://github.com/nasa/openmct> | Apache-2.0 | `[VERIFIED: 2026-11-28]` | Confirmed from `LICENSE.md`; GitHub reports "NOASSERTION". Candidate UI foundation for Phase 5 consoles. |
| CesiumJS | `OSS` | <https://github.com/CesiumGS/cesium> | Apache-2.0 | `[VERIFIED: 2026-11-28]` | Globe/terrain-accurate rendering candidate. |
| Three.js | `OSS` | <https://github.com/mrdoob/three.js> | MIT | `[VERIFIED: 2026-11-28]` | Default 3D renderer. |
| Astropy | `OSS` | <https://github.com/astropy/astropy> | BSD-3-Clause | `[VERIFIED: 2026-11-28]` | Time scales, coordinates, units. |
| Skyfield | `OSS` | <https://github.com/skyfielders/python-skyfield> | MIT | `[VERIFIED: 2026-11-28]` | Ephemerides and pass computation candidate. |
| poliastro | `OSS` | <https://github.com/poliastro/poliastro> | MIT | `[VERIFIED: 2026-11-28]` | **Last push 2023-10-14** — reference material only; do not depend on it without a maintenance decision. |

**License verification rule:** GitHub's license badge is a heuristic (`NOASSERTION` / `Other` are common false negatives). Open the license file and record the actual text.

---

## 4. Correction log

| ID | Date | Previous assumption | Verified reality | Action taken |
| --- | --- | --- | --- | --- |
| C1 | 2026-11-28 | `github.com/SpaceX` is SpaceX's official GitHub organization | It is a personal user account ("Michael Williams", 26 unrelated repos) | Reclassified as `COMMUNITY`; removed from the official source list; documented as an anti-pattern in `AGENTS.md` §7 |
| C2 | 2026-11-28 | TLE is a sufficient orbital data format | 5-digit catalog numbers exhausted 2026-07-11; new objects (6-digit) cannot be published in TLE | Internal model uses state vectors/elements; ingestion uses CelesTrak CSV/JSON GP; TLE only as legacy input |
| C3 | 2026-11-28 | NASA API endpoints are stable | APOD migrated 2026-09-10 (legacy archived 2026-12-01); Earth API archived (Earthdata GIBS); Mars Rover API archived | Adapter layer + deprecation watch required before integration |
| C4 | 2026-11-28 | NASA software is open source | NASA distributes under several release types, some restricted (U.S. only, government purpose) | Record release type per code; only "Open Source Release" maps to `OSS` |

---

## 5. Source evaluation criteria

A source is accepted only if it satisfies all of the following:

1. **Identifiable owner** — a named organization or maintainer with an accountable channel.
2. **Traceable URL** — stable, first-party where possible.
3. **Declared terms** — license, usage policy or terms of use exist and are recorded.
4. **Technical substance** — contains engineering content, data or code, not marketing alone.
5. **Verifiable status** — a request succeeded in the current verification cycle.

Rejected by default: aggregator sites that re-host vendor PDFs, content farms, scraped mirrors, unlicensed reuploads, and repositories with no license whose code would be reused.

## 6. Re-verification cadence

| Source type | Cadence | Trigger for immediate re-check |
| --- | --- | --- |
| API / dataset providers (S9, S10) | Monthly | Endpoint deprecation notice; repeated non-200 |
| Vendor PDFs (S4, S5) | Quarterly | New edition filename; broken link |
| Repositories (S6, S11, OSS table) | Quarterly | License change; archived status |
| Organizational sites (S1, S2, S12, S13) | Quarterly | Restructure notice |

Every re-verification appends a dated row to the verification log (§1) — history is never overwritten.

## 7. Attribution snippets

Use these when reproducing metadata about a source:

```text
SpaceX. "Falcon Payload User's Guide." PDF, edition dated 2025-05-09.
https://content.spacex.com/cms-assets/assets/falcon-users-guide-2025-05-09.pdf (accessed 2026-11-28).
Cited for reference only; no redistribution license asserted.
```

```text
CelesTrak. "CelesTrak Usage Policy." Authored 2026-05-15, updated 2026-11-16.
https://celestrak.org/usage-policy.php (accessed 2026-11-28).
Data used under the CelesTrak Usage Policy; © CelesTrak.
```

```text
r-spacex. "SpaceX-API." Apache License 2.0.
https://github.com/r-spacex/SpaceX-API (accessed 2026-11-28).
Community project; not affiliated with SpaceX.
```
