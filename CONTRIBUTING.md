# CONTRIBUTING.md — Contribution Guidelines

> Owns: how to contribute, code and documentation standards, review checklist, commit conventions.
> Read [`AI_CONTEXT.md`](AI_CONTEXT.md) first — it defines scope, classification and the rules every contribution must satisfy.

---

## 1. Before you start

| Step | Check |
| --- | --- |
| 1 | The topic is in scope ([`AI_CONTEXT.md`](AI_CONTEXT.md) §2). |
| 2 | The content type has a home ([`AI_CONTEXT.md`](AI_CONTEXT.md) §12.1). |
| 3 | Any external source you plan to cite is in [`SOURCES.md`](SOURCES.md), or you add it with a verification date. |
| 4 | You know the artifact's class: `OFFICIAL`, `OSS`, `DOCS`, `DATA`, `COMMUNITY` or `ORIGINAL`. |
| 5 | For a new top-level directory or stack technology: an ADR is required first (§8.4 of `AI_CONTEXT.md`). |

## 2. Ways to contribute

| Contribution | Requirements |
| --- | --- |
| **Fix an error** | Cite the correct source. If a previously verified source changed, add a correction-log entry in `SOURCES.md`. |
| **Add a knowledge page** | Metadata block, ≥3 cited sources, stated limitations, directory README index entry, Spanish mirror or EN-only flag. |
| **Add a source** | Verified URL + HTTP result + date + class + license/terms. Never a "looks useful" link. |
| **Add or improve a dataset/API entry** | Provider, class, license, cadence, auth, rate limits, attribution text, schema version. |
| **Code in a project** | Tests, pinned dependencies, run instructions, data source declared, no scope creep beyond the project README. |
| **Translation** | Same structure and identical identifiers; new terms added to the glossary. |
| **Educational material** | Objectives, prerequisites, worked example, exercise, solution sketch, references. |

## 3. Data and source rules

1. **Never commit redistributable-restricted files.** Vendor PDFs, paywalled papers and imagery without a license stay as links.
2. **Never commit large datasets.** Raw snapshots go to object storage or a local `data/raw/` directory that is git-ignored; commit only schema, small fixtures and retrieval scripts.
3. **Respect provider policies.** CelesTrak: CSV format, one download per update cycle, gzip, stop on non-200 (see [`SOURCES.md`](SOURCES.md) S10). NASA: per-key rate limits, no shared keys.
4. **Scrub fixtures.** Recorded HTTP fixtures must contain no API keys, tokens or personal data.
5. **Date every claim.** "As of YYYY-MM-DD" for anything that changes over time (constellation size, service specs, API surfaces).

## 4. Code standards

| Area | Standard |
| --- | --- |
| Python | PEP 8 enforced by Ruff + Black; type hints on public functions; `pytest` tests. |
| Java | Google Java Format via Spotless; JUnit 5; constructor injection; no field injection. |
| TypeScript | `strict: true`; ESLint + Prettier; no `any` in public APIs. |
| Naming | Units in identifiers (`altitude_m`, `thrust_kn`); no bare physical quantities. |
| Errors | Fail loudly with actionable messages; never swallow exceptions in ingestion paths. |
| Config | Environment variables only; `.env.example` documents each one. |
| Dependencies | Pinned; license checked; recorded in the project README. |
| Docs in code | Explain *why* and *units*, not *what the syntax does*. |

## 5. Documentation standards

- Follow the metadata block in [`AI_CONTEXT.md`](AI_CONTEXT.md) §9.5.
- One H1 per document; heading hierarchy without skipped levels.
- Tables for comparisons, prose for reasoning; no giant bullet walls.
- Code fences always tagged with a language.
- Numbers: SI first, source-supported precision only ([`AI_CONTEXT.md`](AI_CONTEXT.md) §9.4).
- Relative links for intra-repository references; absolute URLs for external sources.
- Every page ends with a **Sources** section.

## 6. Commit and pull request conventions

```text
<type>: <imperative summary ≤72 chars>

Why this change is needed, what it affects, and how it was verified.
List URLs checked with dates.

Refs: #<issue>
```

Types: `docs`, `feat`, `fix`, `chore`, `refactor`, `test`, `data`.

A pull request must state: scope, class of the added content, sources verified, validation performed, and open questions.

## 7. Review checklist (author self-review, then reviewer)

| # | Check |
| --- | --- |
| 1 | Correct directory per placement table. |
| 2 | Metadata block present and accurate. |
| 3 | Every external claim cited; every citation in `SOURCES.md`. |
| 4 | No fabricated numbers, licenses or URLs. |
| 5 | No duplicated content (link to the owning document instead). |
| 6 | Internal links and anchors resolve. |
| 7 | Spanish mirror consistent or explicitly flagged. |
| 8 | Code: runs from clean checkout, tests pass, dependencies pinned. |
| 9 | No secrets, no personal data, no export-controlled material. |
| 10 | `CHANGELOG.md` updated; `AI_CONTEXT.md` updated if context changed. |

## 8. Licensing of contributions

The repository license is **not yet selected** ([`AI_CONTEXT.md`](AI_CONTEXT.md) §15.1 Q1). Until it is:

- Do not claim that contributed content is reusable by third parties.
- Do not import code under a license incompatible with a likely permissive outcome (e.g., strong copyleft into a module intended to be permissive).
- By contributing, you confirm you have the right to submit the material and that it is either original or properly attributed and license-compatible.

## 9. Code of conduct

Be precise, be civil, argue with evidence. Engineering disagreements are resolved by citing sources or running experiments, not by seniority. Harassment, dismissal of beginners' questions and uncredited reuse are not tolerated.

## 10. Reporting problems

Report: broken links, outdated sources, factual errors, license concerns, or policy violations. Include the URL, the observed behavior, the date, and the expected behavior. Factual-error reports are treated as high priority because the repository's value depends on trustworthiness.
