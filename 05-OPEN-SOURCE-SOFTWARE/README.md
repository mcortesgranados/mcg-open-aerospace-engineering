# 05 — Open Source Software

> Status: scaffold · Class: `OSS` · Verified: 2026-11-28

Evaluation and cataloging of aerospace open-source software. This directory answers one question per project: *can I legally and practically use this, and for what?*

## Subdirectories

| Directory | Scope |
| --- | --- |
| [`catalog/`](catalog/) | One record per evaluated project: purpose, license, maintenance signal, dependency weight, verdict |
| [`aerospace-libraries/`](aerospace-libraries/) | Compute libraries: flight dynamics, time/coordinates, propagation, units |
| [`simulation-tools/`](simulation-tools/) | Application-level simulators and renderers |
| [`tooling-and-devops/`](tooling-and-devops/) | CI, containers, linting, structure checks, documentation tooling for this repository |

## Catalog entry template

```markdown
## <project name>

| Field | Value |
| --- | --- |
| Repository | https://github.com/<owner>/<repo> |
| Class | OSS |
| License (SPDX) | <verified from LICENSE file> |
| Maintenance signal | stars, last push date, release cadence |
| Language / runtime |  |
| Aerospace relevance |  |
| Adopt / evaluate / avoid |  |
| Adopted by | which project in 09-ENGINEERING-PROJECTS |
| Risks | copyleft, abandoned, heavy deps, unclear governance |
| Verified | YYYY-MM-DD |
```

## Verified entries (baseline)

| Project | License | Verification | Note |
| --- | --- | --- | --- |
| Orekit | Apache-2.0 | 2026-11-28 | Java flight dynamics; actively maintained; high-fidelity reference |
| OpenRocket | GPL-3.0-or-later | 2026-11-28 | Copyleft: use as an external tool, never linked into permissive modules |
| NASA Open MCT | Apache-2.0 | 2026-11-28 | Mission-control UI framework; candidate for Phase 5 consoles |
| CesiumJS | Apache-2.0 | 2026-11-28 | Globe-accurate rendering |
| Three.js | MIT | 2026-11-28 | Default 3D renderer |
| Astropy | BSD-3-Clause | 2026-11-28 | Time scales, coordinates, units |
| Skyfield | MIT | 2026-11-28 | Ephemerides and passes |
| poliastro | MIT | 2026-11-28 | Reference only — no activity since 2023-10-14 |

Full records with URLs: [`SOURCES.md`](../SOURCES.md) §3.

## Evaluation criteria

| Criterion | Question | Disqualifier |
| --- | --- | --- |
| License | Does an explicit license exist and permit the intended use? | No license file |
| Maintenance | Activity within the last 12 months? Issues triaged? | Abandoned and load-bearing |
| Fit | Does it solve the problem better than a small original implementation? | Adds 10× complexity for marginal gain |
| Dependency weight | How many transitive dependencies, and their licenses? | Unresolvable conflicts |
| Documentation | Can a new user run it from the docs alone? | "Read the source" |
| Verification | Do we have a test or reference output to validate it against? | No way to check correctness |

## Anti-patterns

- Citing a project's README as its license (open the `LICENSE` file).
- Presenting a community API as an official one (see `r-spacex/SpaceX-API`, `[COMMUNITY]`).
- Adopting a library for one function and inheriting a large dependency tree.
- Vendoring GPL code into a permissively licensed module.

## Sources

Per-project URLs and license verification: [`SOURCES.md`](../SOURCES.md) §3; classification rules: [`AI_CONTEXT.md`](../AI_CONTEXT.md) §3.
