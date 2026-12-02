# CHANGELOG.md

All notable changes to this repository are recorded here.
Format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/); versioning will follow [Semantic Versioning](https://semver.org/) once code releases begin.

> This file records **what changed and when**. It does not plan future work ([`ROADMAP.md`](ROADMAP.md)) and does not restate architecture ([`AI_CONTEXT.md`](AI_CONTEXT.md)).

---

## [Unreleased]

- `docs/contacts.html`, linked from the sidebar of `docs/index.html`: the NASA and congressional contact directory gathered on 2 December 2026. Seven sections — the three places NASA publishes its organisation chart (nasa.gov/organization, the Sep 2026 chart PDF, NPD 1000.3F in NODIS), the eleven addresses NASA actually prints, phones and addresses, what is deliberately not published (no executive email, no OCIO/OSBP contact, OLIA postal only), which channel fits which message, the four congressional budget bodies with their FY27 testimony deadlines, and the method. Every address is attributed to the page it was read from; nothing was inferred from a naming pattern.


- `docs/contribution-targets.html`: every repository row is now followed by a description band spanning all 13 columns — at least 500 characters each (generated range 926–1,697, mean ~1,040), built by `tools/targets_desc.py` from the dataset alone: the repository's own description, its stack and licence terms, a direct answer on whether anyone can contribute (yes / appears open / gated / undocumented / closed) with the evidence behind it, activity and size, measured throughput where available, and the score with a reminder that the label is this project's screening, not the maintainers' statement. Sorting carries each band with its row.


- `docs/index.html`: new **Contribution analysis** section plus sidebar entry, linking `contribution-targets.html`, the report, `contributions.md`, the silent index and `contribution-targets.md`. The index previously linked none of them, so the whole post-snapshot layer was unreachable from the entry page.
- `docs/issues/silent/README.md`: now lists all 471 dossiers in a grouped A–Z index. The old file stopped at the top 60, leaving 411 pages reachable only by listing the directory.
- `tools/generate_silent_dossiers.py`: the "Screened" date now comes from the dataset capture (`CapturedOn`) instead of the build clock, so re-running it no longer re-dates 471 files; and it emits the complete dossier index rather than a truncation.


- `docs/repos/nasa-LPDAAC-Data-Resources.html`: the "Basic information" block rebuilt for legibility — four stat tiles (stars, forks, watchers, open issues), then two labelled columns ("Repository" 11 rows, "Contribution scan" 4 rows) with label and value baseline-aligned and values left-aligned, then link pills. Removed three duplications: the description repeated the lede, stars and forks appeared both as chips and as tiles, and the licence printed its SPDX id next to its own long name.

- `docs/repos/nasa-LPDAAC-Data-Resources.html`: a "Glossary of terms" panel between the README and the raw source — 18 entries, rose background with a red left rule to set it apart from the surrounding prose. Expansions are quoted from a named source per entry (the LP DAAC centre page, `stacspec.org`, the sibling repository descriptions); where no source on the page expands a term, the entry describes it instead of guessing, and says so (`GLanCE30`). Entries are keyed by repository in `tools/build_repo_dossier.py`, so each dossier carries its own glossary.

- Per-repository dossiers: `docs/repos/<owner>-<repo>.html` carries the basic facts of one repository (description, language, licence, dates, stars, forks, issues, topics, homepage, plus this project's scan fields) and the README transcribed verbatim, with the raw Markdown kept in a collapsed block. Rows in `docs/contribution-targets.html` link to their dossier from a 📄 emoji in the Repository cell; the page discovers dossiers from the files on disk, so adding one needs no edit to the ranking generator. Built by `tools/build_repo_dossier.py owner/repo`, which reads the GitHub API and `raw.githubusercontent.com` and refuses to write a page unless every source line survives into the rendered text (first run: `nasa/LPDAAC-Data-Resources`, 30/30 lines).

- The Score explanation, transcribed into `docs/contribution-targets.html` as a section ("What the Score means") placed directly above the 209-row table: an inline SVG of the 100-point composition and the four tier bands, the five components with their weights, four worked decompositions, the three counterexamples, and the closing rule "Score >= 90 tells you where to look; Dispatch tells you where to write". The chat widget became inline SVG so the page stays self-contained and works from `file://`.

### Added
- Sortable columns on the 209-row table in `docs/contribution-targets.html`: click a header for ascending, again for descending, a third time to restore the ranking order. Numeric columns sort numerically (`parseFloat`, so 11905 outranks 1408 rather than sorting lexically), tier sorts A→D, status sorts by a defined order rather than alphabetically, and unmeasured cells (`·`) stay at the bottom in both directions so "no data" never reads as "worst". Keyboard: `Enter`/`Space` on a focused header. Header states exposed via `aria-sort`, with the indicator raised to 10 px / 0.5 opacity so the affordance is visible before the click.

### Added
- ``docs/contribution-targets-report.html``: the full Markdown report rendered as a document — 24 tables, 27-entry collapsible contents, 1,400 px measure, 6 px gutter. Generated by ``tools/render_markdown_report.py`` (Python-Markdown with the tables and toc extensions), so the ``.md`` stays the source of truth; ``.md`` links are retargeted to an ``.html`` twin where one exists.
- ``docs/contribution-targets.html``: now the full ranking — all 209 candidates in one table, ordered measured-first then by prior score, with the 15 readings collapsed as expandable blocks and a 6px page gutter. Generated by `tools/render_targets_html.py` from the CSV and evidence JSON, never hand-edited. Rendered, screenshotted at 1280 px and checked for overflow; one CSS defect found and fixed (inline code styling bleeding into the` `<code>` inside `<pre>`, painting a light box over the dark block).
- `docs/contribution-targets.md` and `tools/rank_contribution_targets.py`: the 209 repositories pushed within four months of the capture, ranked by the probability that an outside pull request gets reviewed. The ranking runs twice — a documented prior over the captured fields (process, licence, recency, project size, tracker flag), then measured throughput for the top 15 (open issues, open PRs, merges in 90 days, distinct authors, dispatch). The gap between the two orders is published as its own section.
- Where the prior was wrong, stated per repository: `nasa/LPDAAC-Data-Resources` ranked first at 100 with **0 open issues** and one merge per quarter; `nasa/terra-ui-components` ranked 16th and merges **42 PRs in 90 days**; `nasa/openmct` ranked 96th on 13,234 stars and sits at a dispatch of **0.14** with 60 open PRs.
- `docs/contributions.md` §3c linking the two questions — who publishes a process, versus where a contribution lands.

### Changed
- `AI_CONTEXT.md` revised to v1.5: Project 05 documented as implemented (three tabs, 27 charts, endpoints, module map), the contribution-status model and its six interpretation rules (§7.5.1), MS Access operational rules (§5.6), frontend conventions distilled from real defects (§5.3.1), analytics grouping (§7.5.3), directory tree with `docs/`, `tools/` and `db/`, and a measured state snapshot (25 commits, 595 files, 487/636 without a usable licence, no automated tests). Appendix B now carries the Project 05 run commands.

### Fixed
- Contribution scan under-reported: it probed only CONTRIBUTING.md, CODE_OF_CONDUCT.md and GOVERNANCE.md, so 42 repositories that document contributions in their README were labelled `silent`. A 40-repository sample showed 15 % of them mention contributions there (nasa/astrobee, nasa/XPlaneConnect, nasa/apod-api, nasa/stitchee). The scanner now reads README.md when CONTRIBUTING.md is absent and records the location in a new `guide_source` column. Recomputed: open 12 → 14, documented 95 → 135, silent 513 → 471; guide found in CONTRIBUTING.md 110, README.md 42, nowhere 484.
- The README heuristic had to be tightened first: matching the bare stem `contribut` produced three false positives on "Contributors" thank-you tables out of six sampled hits, so it now requires a heading naming the act or an imperative phrase.
- Pager read "1 rows" for single-result searches.
- Repository column: the description was capped at `62ch` (~401 px), leaving half of the widest column empty. It now fills the cell (`max-width: 100%`), with readability carried by `line-height: 1.5`, a slightly larger size and `text-wrap: pretty`. Measured: 891 px / 123 characters per line over 2 lines at 1440, 1371 px / 246 characters on a single line at 1920, text flush to the cell padding edge (11 px) at both widths, no overflow. The wide measure is a deliberate trade for using the space; a fixed column layout is the alternative if it reads too long.

### Added
- Statistics tab: chart 27 (contribution status by language, stacked, scrollable legend, series coloured with the same hue as the registry chips) and consolidated table 5 (status x top-8 languages plus Not specified and Other, with row and column totals). New aggregate contribution_by_language. The cross-tab shows the shape of the contract: open is 6 of 12 Jupyter Notebook, documented is dominated by Python (27) and C (22), and closed carries 5 repositories with no language at all.

### Fixed
- Successive inserts had left the consolidated tables in the order 5, 4, 1, 2, 3. They are now emitted 1-5 (verified by document position, not just heading text).

### Added
- Statistics tab: charts 25 (contribution status, log axis so the 3-repository gated bar is readable beside the 513-repository silent one) and 26 (contribution status stacked across the ten elapsed-time bins), plus consolidated table 4 — status × elapsed time with row and column totals that both equal 636. New aggregate endpoints: y_contribution_status, contribution_signals, contribution_by_bucket.

### Fixed
- The project README's chart table stopped at 12 rows; charts 13-24 had been implemented and logged but never tabulated. Rows 13-26 are now documented.

### Added
- `recent_days` filter on `GET /api/repositories` (Java-side age conversion, since age is stored as a magnitude plus a unit) and a third tab, "Recent (4 months)": 209 of 636 repositories pushed within 122 days of the snapshot, newest first, 50 per page, with window-scoped KPIs (209 · 33 % · 10 open in the window · 122 days).

### Fixed
- The Recent tab's "open to contributions" KPI was computed from the visible page, so it changed as you paged while its neighbours described the whole window. It now issues its own request with the same `recent_days` filter and reads the total — verified constant at 10 across pages 1 and 2.

### Added
- `tools/generate_silent_dossiers.py` and `docs/issues/silent/`: 471 screening dossiers, one per silent repository, plus an index. Each states why the repository is silent, what is particular about it, whether an issue is worth filing, and a paste-ready draft when it is. Buckets: no-license-active 53, licensed-active 79, no-license-dormant 30, licensed-dormant 32, abandoned 277 — only 132 are worth an issue at all, and 277 are explicitly "do not file".

### Fixed
- Dossiers initially treated GitHub's `Other` license label as "reuse is permitted". `Other` means a licence file exists but could not be classified, so the generator now distinguishes missing / unclassified / named, and the text says the terms must be read.

### Added
- Contribution legend on the Registry tab: six cards (open, documented, silent, gated, closed, unscanned) with the signal combination, a plain-language definition and the live count, so a chip's meaning is documented in the UI rather than only in the scanner.

### Fixed
- Legend cards rendered without their status modifier class, so all six left borders were grey; the grid also produced a lopsided 4+2 layout at 1280 px. Cards now carry `legendCard status-<name>`, the grid minimum is 320 px (3+3), and the monospace signals line was being overridden by the card paragraph rule — it has its own selector and a darkened colour (4.37:1 → 5.66:1).

### Added
- `tools/scan_contributions.py`: probes all 636 repositories for a contribution contract (CONTRIBUTING.md, CODE_OF_CONDUCT.md, GOVERNANCE.md via raw.githubusercontent, plus has_issues from the API) and derives `contribution_status`: open 12, documented 95, silent 513, gated 3, closed 13. Cached in db/contribution_cache.json, ~80 s for the full scan, no token required.
- Registry schema: seven new columns — has_contributing, has_code_of_conduct, has_governance, issues_enabled, contribution_score, contribution_status, contribution_checked — plus an index on contribution_status.
- API: `contribution_status` filter, `by_contribution_status` in /api/stats, and the new fields in every row payload.
- UI: a Contribution column with colour-coded chips, a filter dropdown, and a KPI card for the 12 open repositories.
- `docs/contributions.md`: the contribution ledger — field definitions, status vocabulary, the 12-repository shortlist, named counterexamples and the rule that a fork is never described as accepted.

### Fixed
- `/api/filters` omitted `contribution_statuses` while the client already consumed it, which threw on render and blanked the entire page. The field is returned and the client now guards the property rather than the object.

### Changed
- Registry table: Language, License, Updated and Public are centre-aligned; Repository stays left. Language and license values render as coloured chips driven by src/palette.ts: twelve brand hues for the dominant languages, Apache-2.0/MIT/BSD fixed, and every other label assigned from a sorted registry (slot = index % FREE_SLOTS, tone = index / FREE_SLOTS) so no two of the 44 languages can share a chip. Verified: 44/44 distinct, centring delta 0.0 px, worst contrast raised from 4.66:1 to 5.46:1.

### Added
- Statistics tab doubled to 24 ECharts charts and three consolidated tables. New aggregates: elapsed-time bins, pushes by year, month x year heatmap, cumulative age curve, elapsed bins per language, licensed-only license mix, volume-vs-mean-age scatter, license coverage per language, reported age unit, description length, language coverage gauge and a metadata funnel.
- Consolidated table 1, "repositories by elapsed time": ten bins from < 1 hour to > 3 years with count, share, cumulative share, licensed count and % licensed, median bin highlighted and paired with chart 13. It answers the operational question directly: 41.7 % of the 636 repositories were last modified more than three years ago, the median sits in the 1-3 year bin, and licence coverage halves between the newest and oldest bins.
- Statistics tab in Project 05 with 12 ECharts charts over a new `GET /api/analytics` aggregate: language and license distributions, coverage doughnuts, age buckets, 24-month push history, most/least recently pushed, mean age by language, stacked license-by-bucket, language treemap and a coverage gauge, plus two consolidated tables (license share; age bucket × license). ECharts is lazy-loaded, so the Registry tab ships 223 KB and the charts arrive as a separate 1.1 MB chunk on first open.
- `LandingController` in Project 05: `GET /` returns a small HTML index instead of the Spring whitelabel 404. It states what the service is, links the three endpoints and the React client, and records that unknown paths still 404.
- `09-ENGINEERING-PROJECTS/05-nasa-repository-registry/`: first working code in the repository — Spring Boot 3.5 API over the Access registry (UCanAccess, JdbcTemplate, explicit DataSource) plus a React 19 + TypeScript + Vite client with search, language/license/age filters, sortable columns and pagination. Verified in-browser: 636 rows, 26 pages, `q=flight` → 44, `language=Python` → 170, no console errors, no layout overflow at 1280 px.
- Registry identifiers renamed to lower case: table `nasa_github_repositories`, columns `repo_id`, `full_name`, `repo_name`, `owner`, `language`, `license`, `age_value`, `age_unit`, `is_public`, `url`, `description`, `last_pushed`, `captured_on`; files `db/nasa_github_repositories.accdb` and `.csv`.
- `tools/export_nasa_repos.py` gains the matching default output path.
- `tools/check_tables.py`: escaped pipes (`\|`) inside a cell are no longer counted as column separators.
- `.gitignore`: `.tools/`, `cp.txt`, `*.err`, `*.accdb`.

- `tools/export_nasa_repos.py`: exports a GitHub organisation's public repositories to CSV, splitting "last updated" into `AgeValue` (integer) and `AgeUnit` (minutes/hours/days/weeks/months/years).
- `tools/build_access_db.ps1`: builds an MS Access `.accdb` with the `nasa_github_repositories` table — 13 fields, primary key, unique `full_name` index, three lookup indexes, per-field descriptions and validation rules.
- `08-DATASETS-AND-APIS/datasets/nasa-repositories.md`: dataset record for the registry — schema, rebuild commands, snapshot metrics, limitations.
- Registry populated with all 636 public `nasa` repositories (2026-11-29): 44 languages, 9 license labels, 108 without language, 261 without license.
- `docs/sources/s6-nasa-github.html`: first per-source dossier. Expands register entry S6 (NASA on GitHub) into nine sections — at-a-glance record, why the source qualifies, seven individually verified repositories with licenses and activity, the license-detection trap (NOASSERTION vs Apache-2.0 vs NOSA 1.3), the GitHub-versus-Software-Catalog distinction, a six-step adoption checklist, handling rules, limitations and the request-by-request verification log.
- Index sources table: S6 links to its dossier and carries a `dossier` chip.
- Sidebar and chip contrast raised to WCAG AA (`.warn` text `#a33d00`, micro-labels `#546e7a`).

### Changed
- S6 dossier: new section 9, "Sequencing: why GitHub comes before the Software Catalog" — records the prioritisation decision, the access-cost asymmetry, the metadata-versus-code distinction and the next three steps. The verification log is renumbered to section 10.
- Shared stylesheet: `.clean` list rules now cover ordered lists as well as bulleted ones.
- Verified-sources register: each of the 13 entries now carries a full-width description row (`colspan="5"`, 450–513 characters) stating what the source is, what it is used for in this repository, and the handling constraint that follows from its class and license.
- Traceability tints moved from positional (`nth-child`) to semantic group classes (`g-spacex`, `g-nasa-docs`, `g-nasa-data`, `g-community`, `g-esa`, `g-jpl`), so inserting rows no longer shifts the colour mapping.
- Visual index restyled to a light theme (`docs/index.html`, `docs/index.es.html`): light page background with white content area, blue/green/purple heading hierarchy, blue note cards, amber callouts, bordered tables with per-row colour markers and hover highlight, and a right-aligned grey footer. Applied in both languages with a shared stylesheet block.
- The verified-sources register uses the traceability table variant: grouped row tints, gradient header and colour-coded `S1…S13` identifiers with left borders.
- Fixed a 226 px horizontal overflow below 826 px viewport width by adding `min-width: 0` to the layout column and grid children, and `max-width: 100%` to table wrappers. Verified at 1440 px, 600 px and 380 px with zero page-level scroll.

### Planned
- Phase 1 content: discipline overview pages, vehicle dossiers, glossary expansion.
- `tools/check_structure.py`, markdownlint configuration, link-check CI workflow.
- Repository license decision (blocks external reuse claims).

---

## [0.1.0] — 2026-11-28

### Added — Foundation

- `AI_CONTEXT.md`: foundational context — vision, scope, information classification, repository architecture (11 top-level directories, 54 leaf directories), technology stack with per-technology roles, verified reference sources, four engineering project specifications, five-phase roadmap summary, documentation and language policy, 16 permanent AI development rules, context-file ownership map, workflow conventions, quality gates, risk and legal boundaries, open questions.
- `AGENTS.md`: executable operating instructions for AI coding agents — pre-flight checks, hard constraints, standard workflows, validation commands, required report format, escalation rules, anti-patterns.
- `ROADMAP.md`: five phases with 31 milestones, measurable exit criteria, dependency graph, cross-cutting workstreams, risk gates.
- `ARCHITECTURE.md`: component responsibilities, context diagram, three versioned integration contracts (telemetry frame, orbital state, alert event), storage layout, ingestion pipeline, deployment topology, non-functional requirements, ADR index, extension points.
- `SOURCES.md`: full records for 13 primary sources and 8 open-source components with class, license/terms, technical relevance, verification method and date; verification log; correction log; evaluation criteria; re-verification cadence; attribution snippets.
- `CONTRIBUTING.md`: contribution paths, data and source rules, code and documentation standards, commit conventions, 10-point review checklist, licensing caveat.
- `README.md`: bilingual public entry point with navigational map, project table, status and disclaimers.
- `CHANGELOG.md`: this file.
- `.gitignore`: Python, Java, Node, environment, data and IDE exclusions.
- `tools/check_links.py`: validates relative links and heading anchors across all Markdown files (GitHub-compatible slug generation).
- `tools/check_tables.py`: validates pipe-count consistency within Markdown tables.
- `docs/index.html`: self-contained English visual index of the project state — 13 sections covering what was built, directory map, governance documents, the four project specs, stack, verified sources, the four corrections, roadmap, executed validation, open questions and next steps. No JavaScript, no external assets, opens offline from `file://`.
- `docs/index.es.html`: Spanish mirror of the visual index, with a language switcher in both directions.
- `README.md`: link to the visual index in both language sections (EN → `docs/index.html`, ES → `docs/index.es.html`).
- `10-EDUCATION-AND-RESEARCH/glossary/README.md`: bilingual EN/ES glossary (93 terms across propulsion, orbital mechanics, flight mechanics, avionics, communications, reliability and data/AI), marked normative for repository terminology.

### Added — Repository structure

- 11 top-level directories (`01-SPACEX` … `11-REFERENCES`), each with an index `README.md`.
- 54 leaf directories covering vehicles, agencies, engineering disciplines, satellites, open-source software, AI subfields, simulation areas, data engineering, four engineering projects, education, and references.

### Added — Engineering project specifications

- `09-ENGINEERING-PROJECTS/01-aerospace-mission-control/README.md`
- `09-ENGINEERING-PROJECTS/02-starlink-constellation-tracker/README.md`
- `09-ENGINEERING-PROJECTS/03-ai-rocket-telemetry-analyzer/README.md`
- `09-ENGINEERING-PROJECTS/04-rocket-digital-twin/README.md`

### Corrected — Source verification

- **C1:** `github.com/SpaceX` reclassified. Verified to be a personal GitHub user account with 26 unrelated repositories, not a SpaceX organization. Removed from the official source list.
- **C2:** TLE confirmed unusable as an internal orbital data model — 5-digit catalog numbers were exhausted on 2026-07-11, and 6-digit objects cannot be published in TLE. Ingestion uses CelesTrak CSV/JSON GP formats.
- **C3:** NASA API surface changes recorded — APOD migrated 2026-09-10 (legacy archived 2026-12-01), Earth API archived in favor of Earthdata GIBS, Mars Rover API archived.
- **C4:** NASA software release types documented; "NASA software is open source" is inaccurate and was removed as an assumption.

### Notes

- No executable code yet: Phase 1 is documentation and structure only.
- No repository license selected; reuse rights are not granted until resolved.
