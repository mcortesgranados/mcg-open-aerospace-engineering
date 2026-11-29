# AGENTS.md — Operating Instructions for AI Coding Agents

Applies to any AI agent (and to humans acting with AI assistance) modifying this repository.

**Precedence:** [`AI_CONTEXT.md`](AI_CONTEXT.md) defines *what* and *why* and wins on any conflict. This file defines *how*: the executable workflow, checks and report format.

---

## 1. Pre-flight (mandatory, in order)

| Step | Action | Stop condition |
| --- | --- | --- |
| 1 | Read [`AI_CONTEXT.md`](AI_CONTEXT.md) completely. | — |
| 2 | Read the `README.md` of every directory you will touch. | Directory missing → report, do not invent a new tree. |
| 3 | Read [`SOURCES.md`](SOURCES.md) if the task involves any external reference, dataset or API. | Source unverified → verify or mark `[UNVERIFIED]`. |
| 4 | Inspect existing files (`read`, `grep`) before creating or replacing. | Never overwrite content you have not read. |
| 5 | State the plan: files to create/modify, assumptions, verification to be performed. | Task ambiguous and blocking → ask one focused question. |

## 2. Hard constraints

| # | Constraint |
| --- | --- |
| A1 | Do not rename, move or delete existing paths without an ADR and a `CHANGELOG.md` entry. |
| A2 | Do not fabricate URLs, repositories, APIs, licenses, numbers, benchmarks or citations. |
| A3 | Do not present proposals or assumptions as verified facts — use the markers in `AI_CONTEXT.md` §0. |
| A4 | Do not copy long verbatim passages from `DOCS`-class sources; summarize and cite. |
| A5 | Do not commit credentials, tokens, personal data or export-controlled material. |
| A6 | Do not add a dependency without a license check and a pin. |
| A7 | Do not create a new top-level directory without an ADR (see `AI_CONTEXT.md` §8.4). |
| A8 | Do not duplicate content that already has an owning document; link instead (§12.5). |
| A9 | Keep `AI_CONTEXT.md` consistent: if you change architecture, scope, stack or rules, update the relevant section in the same change. |
| A10 | Every content page carries the metadata block (`Status`, `Class`, `Verified`, `Sources`). |

## 3. Standard workflows

### 3.1 Add a knowledge page

```text
1. Determine the directory via the placement table (AI_CONTEXT §12.1).
2. Create `lower-kebab-case.md` with the metadata block.
3. Structure: Purpose → Concepts → Engineering detail → Examples → Limitations → Sources.
4. Cite each external fact inline with its URL; add the source to SOURCES.md if new.
5. Add an entry to the directory README index.
6. If substantive, add a Spanish mirror or flag the page as EN-only.
```

### 3.2 Add or update a source

```text
1. Request the URL (redirects enabled); record final URL + HTTP status + date.
2. Assign class: OFFICIAL | OSS | DOCS | DATA | COMMUNITY.
3. Check the actual LICENSE file for OSS; record the SPDX identifier.
4. Add a row to SOURCES.md with relevance, documentation available, license, verification date.
5. If it replaces a previous entry, add a line to the correction log instead of deleting history.
```

### 3.3 Add an engineering code project milestone

```text
1. Read the project README spec; do not extend scope beyond its functional requirements.
2. Create the module inside the project directory only.
3. Pin dependencies; provide `.env.example` for any configuration.
4. Add unit tests; add integration tests where a boundary is crossed (DB, queue, HTTP).
5. Document: run command, expected output, data source and its class.
6. Update the project README status, ROADMAP milestone state and CHANGELOG.
```

### 3.4 Deprecate or replace content

```text
1. Do not delete silently: move to a `deprecated/` subfolder or mark the page `Status: deprecated` with a date and a pointer to the replacement.
2. Add a CHANGELOG entry explaining why.
3. Update every inbound link.
```

## 4. Validation before reporting completion

Run what exists; never claim a check you did not run.

```bash
# Markdown structure and internal links (available now)
python tools/check_links.py               # relative links + heading anchors
python tools/check_tables.py              # table column consistency
lychee --offline --include-fragments .    # optional second opinion

# External links (only when you added or changed URLs)
lychee --max-concurrency 4 SOURCES.md

# Per-project
cd 09-ENGINEERING-PROJECTS/01-aerospace-mission-control && ./mvnw -q test
cd 09-ENGINEERING-PROJECTS/02-starlink-constellation-tracker && pytest -q
cd 09-ENGINEERING-PROJECTS/03-ai-rocket-telemetry-analyzer && pytest -q
cd 09-ENGINEERING-PROJECTS/04-rocket-digital-twin && pytest -q
```

Manual checks when tooling is absent: every relative link resolves; every anchor exists; every new external claim has a URL and a date; no duplicated section.

## 5. Required report format

```markdown
## Summary
<one paragraph: what was done and why>

## Created
- path — purpose

## Modified
- path — what changed and why

## Verification
- <check performed> → <result>
- <URLs checked> → <status + date>

## Open questions / follow-ups
- <item>
```

Never report completion without this structure. A bare "done" is treated as an incomplete task.

## 6. Escalate instead of guessing

Stop and report when: a required file or dataset is missing; a source contradicts another source; a license is unclear; the task requires a decision with legal, financial or security consequences; a requested number cannot be cited.

Report format: what was attempted, what blocked it, what is needed, and the safest available alternative.

## 7. Anti-patterns observed in practice

| Anti-pattern | Correct behavior |
| --- | --- |
| Treating `github.com/SpaceX` as an official SpaceX source | It is a personal account; classify as `COMMUNITY` and never cite as official. |
| Storing downloaded PDFs of vendor guides | Link + metadata only; redistribution is not licensed. |
| Using TLE as the internal orbital data model | TLE cannot represent 6-digit catalog numbers (exhausted 2026-07-11); use CelesTrak CSV/JSON GP formats. |
| Reporting model accuracy on time-series data | Report precision/recall at a stated false-alarm budget, with detection delay. |
| Adding a "quick" second explanation of a concept | Link to the owning page. |
| Guessing a library's license from its README | Open the `LICENSE` file; record SPDX. |
