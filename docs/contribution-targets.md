# Contribution targets — the recently active repositories, ranked

Companion to [the silent-repository dossiers](issues/silent/README.md) and the
[contribution ledger](contributions.md). Those answer *who publishes a process*.
This one answers a different and more practical question:

> Of the 209 repositories with a push in the last four months, where is an
> outside pull request most likely to be reviewed and merged?

Rendered as a single page carrying all 209 rows: [`contribution-targets.html`](contribution-targets.html).
This report as a document: [`contribution-targets-report.html`](contribution-targets-report.html).

Window: **122 days** before the capture, 2026-11-27 14:33:35. Candidates: **209** of 636.

## The ranking is a prior, not a measurement

Nobody can compute the probability that a maintainer answers a stranger. What
follows is a documented heuristic built from the captured fields, with the
weights written down so the order can be argued with rather than trusted.

| Component | Max | What it is trying to capture |
| --- | --- | --- |
| **Process** | 30 | Is there a stated route for outside work? guide + conduct + tracker 30, guide + tracker 24, guide but tracker closed 12, tracker only 6, neither 0. |
| **Licence** | 22 | Can the contribution legally land? Apache/MIT 22, BSD 18, copyleft 14, GitHub "Other" 5, none 0. |
| **Activity** | 22 | Is the project alive? ≤14 d 22, ≤30 d 18, ≤60 d 14, ≤90 d 9, else 5. |
| **Fit** | 16 | Is one PR visible? 20–499 ★ 16, 5–19 ★ 13, 500–1999 ★ 11, <5 ★ 7, ≥2000 ★ 6. |
| **Channel** | 10 | Is there an open issue tracker to discuss in first? |

Tiers: **A** ≥ 80, **B** 66–79, **C** 50–65, **D** < 50.

**What the score cannot see.** Whether a maintainer actually replies. Whether
the last ten outside PRs were merged or ignored. Whether the guide is current or
a 2019 template. Those are page-level facts, so they were checked by hand for the
top of the list — those rows are marked ✔ and get a full reading; every other row
is screening data only and its position is a prior, not a finding.

## Shape of the result

- **209** repositories inside the four-month window.
- Tier A: **45** · B: **53** · C: **64** · D: **47**.
- By contribution status: silent 108, documented 85, open 10, closed 4, gated 2.

## The measured cohort — 15 repositories read page by page

For these, the prior was replaced by observation. Four numbers come from the
GitHub API on the capture date: open issues, open PRs, PRs merged in the
preceding 90 days, and how many distinct people those merges belong to.

**Dispatch** is `merged / (merged + open)` — the share of incoming work that
actually lands. It is the single most predictive number here: it separates
projects that are reviewed from projects that merely accept pull requests.

| Measured # | Repository | Verdict | Merged 90 d | Open PRs | Dispatch | Open issues | Authors | Prior rank |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | [nasa/terra-ui-components](https://github.com/nasa/terra-ui-components) | Strong | 42 | 11 | 0.79 | 9 | 8 | 16 |
| 2 | [nasa/ncompare](https://github.com/nasa/ncompare) | Strong | 6 | 4 | 0.6 | 19 | 5 | 3 |
| 3 | [nasa/cFS](https://github.com/nasa/cFS) | Strong, domain-gated | 53 | 17 | 0.76 | 83 | 8 | 4 |
| 4 | [nasa/spacewasm](https://github.com/nasa/spacewasm) | Strong, language-gated | 47 | 10 | 0.82 | 13 | 10 | 20 |
| 5 | [nasa/fprime](https://github.com/nasa/fprime) | Strong, large | 48 | 14 | 0.77 | 86 | 19 | 18 |
| 6 | [nasa/fpp](https://github.com/nasa/fpp) | Strong, language-gated | 45 | 3 | 0.94 | 87 | 8 | 12 |
| 7 | [nasa/Common-Metadata-Repository](https://github.com/nasa/Common-Metadata-Repository) | Good, language-gated | 32 | 6 | 0.84 | 19 | 8 | 6 |
| 8 | [nasa/mmt](https://github.com/nasa/mmt) | Good, backlogged | 16 | 18 | 0.47 | 18 | 4 | 5 |
| 9 | [nasa/cFE](https://github.com/nasa/cFE) | Conditional, latency | 34 | 41 | 0.45 | 59 | 8 | 21 |
| 10 | [nasa/gesdisc-meditor](https://github.com/nasa/gesdisc-meditor) | Conditional, bottlenecked | 2 | 3 | 0.4 | 20 | 2 | 15 |
| 11 | [nasa/LPDAAC-Data-Resources](https://github.com/nasa/LPDAAC-Data-Resources) | PR-only: nothing to pick up | 1 | 2 | 0.33 | 0 | 1 | 1 |
| 12 | [nasa/GEDI-Data-Resources](https://github.com/nasa/GEDI-Data-Resources) | PR-only: nothing to pick up | 1 | 2 | 0.33 | 3 | 1 | 2 |
| 13 | [nasa/bingo](https://github.com/nasa/bingo) | Process without capacity | 1 | 1 | 0.5 | 5 | 1 | 7 |
| 14 | [nasa/VITALS](https://github.com/nasa/VITALS) | PR-only, too small to read | 3 | 0 | 1.0 | 0 | 2 | 13 |
| 15 | [nasa/openmct](https://github.com/nasa/openmct) | Skip: queue exceeds capacity | 10 | 60 | 0.14 | 40 | 3 | 96 |

> Small samples are labelled as such in the readings. A dispatch of 1.00 built on
> three merges and no open PRs is not evidence of responsiveness; it is an absence
> of data.

### 1. nasa/terra-ui-components - Strong

Prior score **91** (tier A, rank 16) · documented · MIT License · pushed 2 d before the capture · 11 ★

| Open issues | Open PRs | Merged, 90 d | Distinct authors | Dispatch |
| --- | --- | --- | --- | --- |
| 9 | 11 | 42 | 8 | 0.79 |

**Prior said:** 91 - contribution guide + open tracker, no code of conduct; MIT; pushed 2d ago; 11 stars - very small, audience may be thin; issue tracker open.

**Contribution guide:** CONTRIBUTING.md is a 322-byte pointer to terra-ui.netlify.app/about/contributing/ - real guidance, hosted outside the repository

**Why this probability:** The strongest measured combination in the cohort: 42 merges in 90 days into a single component library, with eight distinct people landing work. Two handles in the merged set (benforshey, LiamHeffernan) do not look like staff accounts, which is the closest thing to evidence that an outside contributor is welcome - I did not verify their affiliation, only that the project merges work from more than a handful of recurring names. Nine open issues is the right size: enough to find work, few enough that yours is not invisible. The one soft spot is licensing: LICENSE.md carries the MIT notice of A Beautiful Site, LLC (the Shoelace lineage the components build on), not a NASA copyright line, and no contributor agreement is published.

**Where to start:** #121 (location placeholder allows an unintended new plot) or #118 (generalise layer diffing in terra-map). Avoid #76 and #79 - both already have open PRs (#124, #126).

### 2. nasa/ncompare - Strong

Prior score **96** (tier A, rank 3) · open · Apache License 2.0 · pushed 27 d before the capture · 34 ★

> Compare the structure of two netCDF (or HDF5) files

| Open issues | Open PRs | Merged, 90 d | Distinct authors | Dispatch |
| --- | --- | --- | --- | --- |
| 19 | 4 | 6 | 5 | 0.6 |

**Prior said:** 96 - contribution guide + code of conduct + open tracker; Apache-2.0; pushed 27d ago; 34 stars - one PR is visible to the maintainers; issue tracker open.

**Contribution guide:** 7.4 KB guide: protected develop/main, feature/issue-N branches, changelog entry per PR, tests required per PR, review conventions

**Why this probability:** Lower throughput than the large projects but the best odds of a *substantive* first review. Nineteen open issues, and the ones visible on the tracker were all filed by the same maintainer (danielfromearth) with a precise title and a proposed direction - the triage work a newcomer usually has to do is already done. The process is unusually explicit for a 34-star tool, which cuts both ways: your PR will be held to the changelog and test conventions, and it will be read. Dispatch of 0.60 on a base of six merges is a small sample; treat it as 'steady', not 'fast'.

**Where to start:** #366 (route colour through the Outputter instead of mutating colorama globals) is the cleanest bounded refactor. #363 (h5py imported before netCDF4 breaks the CLI on Linux) is a real user-facing bug open since 30 August.

### 3. nasa/cFS - Strong, domain-gated

Prior score **95** (tier A, rank 4) · open · Apache License 2.0 · pushed 0 d before the capture · 1597 ★

> The Core Flight System (cFS)

| Open issues | Open PRs | Merged, 90 d | Distinct authors | Dispatch |
| --- | --- | --- | --- | --- |
| 83 | 17 | 53 | 8 | 0.76 |

**Prior said:** 95 - contribution guide + code of conduct + open tracker; Apache-2.0; pushed 0d ago; 1597 stars - mid-size, review queue is longer; issue tracker open.

**Contribution guide:** CONTRIBUTING.md plus a coding standard, and two open issues labelled 'good first issue' (cFE has three; no other repository in this cohort uses the label)

**Why this probability:** Highest raw throughput here, and the only project that explicitly maintains entry-level labels. The obstacle is not process but physics: this is C flight software with a mandated coding standard, a formal review culture, and a domain vocabulary (software bus, table services, apps) that takes weeks to absorb. High probability of review, low probability that a casual PR is the right shape.

**Where to start:** Filter the tracker by the 'good first issue' label - there are two open.

### 4. nasa/spacewasm - Strong, language-gated

Prior score **89** (tier A, rank 20) · documented · Apache License 2.0 · pushed 4 d before the capture · 1637 ★

> A flight-compliant WebAssembly interpreter.

| Open issues | Open PRs | Merged, 90 d | Distinct authors | Dispatch |
| --- | --- | --- | --- | --- |
| 13 | 10 | 47 | 10 | 0.82 |

**Prior said:** 89 - contribution guide + open tracker, no code of conduct; Apache-2.0; pushed 4d ago; 1637 stars - mid-size, review queue is longer; issue tracker open.

**Contribution guide:** CONTRIBUTING.md present; issues enabled; no code of conduct

**Why this probability:** The surprise of the cohort. 1,637 stars and still merging 47 PRs per quarter from ten people, which is unusual at that size - most projects this popular have a queue. Thirteen open issues is workable. The gate is Rust plus WASM runtime internals; there is no beginner path here, but for someone who already writes Rust this is the highest-throughput realistic target.

### 5. nasa/fprime - Strong, large

Prior score **90** (tier A, rank 18) · open · Apache License 2.0 · pushed 0 d before the capture · 11905 ★

> F´ - A flight software and embedded systems framework

| Open issues | Open PRs | Merged, 90 d | Distinct authors | Dispatch |
| --- | --- | --- | --- | --- |
| 86 | 14 | 48 | 19 | 0.77 |

**Prior said:** 90 - contribution guide + code of conduct + open tracker; Apache-2.0; pushed 0d ago; 11905 stars - large project, PR competes with a backlog; issue tracker open.

**Contribution guide:** CONTRIBUTING.md, code of conduct and governance all present - the complete process set

**Why this probability:** Nineteen distinct authors in 90 days is the widest contributor base measured, and the handle set does not look like a single team (I did not verify individual affiliations). The complete process trio (guide, conduct, governance) means expectations are written down. Against that: 11,905 stars, 86 open issues, and a rigorous C++ flight-software standard. Your PR will be reviewed; it will also be compared to work by people who do this full time. Good second contribution, difficult first one.

### 6. nasa/fpp - Strong, language-gated

Prior score **94** (tier A, rank 12) · documented · Apache License 2.0 · pushed 11 d before the capture · 125 ★

> F Prime Prime: A modeling language for F Prime

| Open issues | Open PRs | Merged, 90 d | Distinct authors | Dispatch |
| --- | --- | --- | --- | --- |
| 87 | 3 | 45 | 8 | 0.94 |

**Prior said:** 94 - contribution guide + open tracker, no code of conduct; Apache-2.0; pushed 11d ago; 125 stars - one PR is visible to the maintainers; issue tracker open.

**Contribution guide:** CONTRIBUTING.md present; issues enabled; no code of conduct

**Why this probability:** The highest dispatch ratio in the cohort - 45 merges against 3 open PRs means almost nothing sits unanswered. FPP is F´'s modelling and analysis tool, written in Scala, with a formal-methods flavour. Excellent odds if you write Scala; near zero otherwise. The 87 open issues suggest the maintainers themselves are the bottleneck for new work even though PRs clear fast.

### 7. nasa/Common-Metadata-Repository - Good, language-gated

Prior score **94** (tier A, rank 6) · documented · Apache License 2.0 · pushed 2 d before the capture · 403 ★

> The Common Metadata Repository (CMR) is a high-performance, high-quality, continuously evolving metadata system that catalogs Earth Science data and associated service metadata records. These metadata records are registered, modified, discovered, and accessed through programmatic interfaces leveraging standard protocols and APIs.

| Open issues | Open PRs | Merged, 90 d | Distinct authors | Dispatch |
| --- | --- | --- | --- | --- |
| 19 | 6 | 32 | 8 | 0.84 |

**Prior said:** 94 - contribution guide + open tracker, no code of conduct; Apache-2.0; pushed 2d ago; 403 stars - one PR is visible to the maintainers; issue tracker open.

**Contribution guide:** CONTRIBUTING.md present; issues enabled; no code of conduct

**Why this probability:** A healthy backend: 32 merges, only 6 open PRs, eight authors. The gate is Clojure - CMR is NASA's Earthdata metadata system and its server side is Clojure with Elasticsearch. Very few contributors can read it, which is exactly why the ones who can are valuable, and exactly why a newcomer cannot start cold.

### 8. nasa/mmt - Good, backlogged

Prior score **94** (tier A, rank 5) · documented · Apache License 2.0 · pushed 2 d before the capture · 105 ★

> NASA's Metadata Management Tool.

| Open issues | Open PRs | Merged, 90 d | Distinct authors | Dispatch |
| --- | --- | --- | --- | --- |
| 18 | 18 | 16 | 4 | 0.47 |

**Prior said:** 94 - contribution guide + open tracker, no code of conduct; Apache-2.0; pushed 2d ago; 105 stars - one PR is visible to the maintainers; issue tracker open.

**Contribution guide:** CONTRIBUTING.md present; issues enabled; no code of conduct

**Why this probability:** Steady but constrained: four people merging at roughly the same rate as PRs arrive, so the open queue never shrinks. MMT is the Earthdata metadata curation UI (JavaScript frontend). A reasonable target with the honest expectation that review may take a few weeks rather than days.

### 9. nasa/cFE - Conditional, latency

Prior score **89** (tier A, rank 21) · documented · Apache License 2.0 · pushed 5 d before the capture · 535 ★

> The Core Flight System (cFS) Core Flight Executive (cFE)

| Open issues | Open PRs | Merged, 90 d | Distinct authors | Dispatch |
| --- | --- | --- | --- | --- |
| 59 | 41 | 34 | 8 | 0.45 |

**Prior said:** 89 - contribution guide + open tracker, no code of conduct; Apache-2.0; pushed 5d ago; 535 stars - mid-size, review queue is longer; issue tracker open.

**Contribution guide:** CONTRIBUTING.md plus coding standard; three open issues labelled 'good first issue'

**Why this probability:** Same family and standards as cFS, but the queue is the story: 41 open PRs against 34 merges over 90 days means the backlog is larger than the merge stream. Three 'good first issue' labels make it approachable on paper; expect latency in practice. Reasonable if you specifically want cFS core experience and can wait.

**Where to start:** Filter by 'good first issue' - three open.

### 10. nasa/gesdisc-meditor - Conditional, bottlenecked

Prior score **91** (tier A, rank 15) · documented · MIT License · pushed 2 d before the capture · 8 ★

| Open issues | Open PRs | Merged, 90 d | Distinct authors | Dispatch |
| --- | --- | --- | --- | --- |
| 20 | 3 | 2 | 2 | 0.4 |

**Prior said:** 91 - contribution guide + open tracker, no code of conduct; MIT; pushed 2d ago; 8 stars - very small, audience may be thin; issue tracker open.

**Contribution guide:** CONTRIBUTING.md present; issues enabled; MIT licensed

**Why this probability:** The clearest example of a project where issues accumulate faster than they close: 20 open against 2 merges in 90 days from two people. MIT-licensed TypeScript on an 8-star repository, so the code is approachable - the review bandwidth is not. Worth watching, not worth counting on.

### 11. nasa/LPDAAC-Data-Resources - PR-only: nothing to pick up

Prior score **100** (tier A, rank 1) · open · Apache License 2.0 · pushed 2 d before the capture · 81 ★

> This repository is a place to find data user resources that demonstrate how to use LP DAAC tools, services, and data.

| Open issues | Open PRs | Merged, 90 d | Distinct authors | Dispatch |
| --- | --- | --- | --- | --- |
| 0 | 2 | 1 | 1 | 0.33 |

**Prior said:** 100 - contribution guide + code of conduct + open tracker; Apache-2.0; pushed 2d ago; 81 stars - one PR is visible to the maintainers; issue tracker open.

**Contribution guide:** CONTRIBUTING.md present; issues enabled but the tracker is empty

**Why this probability:** Ranked first by the model and it is not a work queue. The repository is a curated collection of tutorial notebooks published under the LP DAAC account; changes arrive as their own PRs. One merge in 90 days from one author. The model saw 'guide + conduct + open tracker + freshly pushed' and scored 100, which is precisely the blindness the verification step exists to catch: an empty tracker is not an open door, it is an absent conversation. If you want in, the move is to open an issue proposing a specific notebook, not a surprise PR.

**Where to start:** No open issue to take. Propose the notebook first - the tracker is empty, so a proposal costs the maintainer nothing to consider.

### 12. nasa/GEDI-Data-Resources - PR-only: nothing to pick up

Prior score **100** (tier A, rank 2) · open · Apache License 2.0 · pushed 9 d before the capture · 110 ★

> This repository provides guides, short how-tos, and tutorials to help users access and work with data from the Global Ecosystem Dynamics Investigation (GEDI) mission.

| Open issues | Open PRs | Merged, 90 d | Distinct authors | Dispatch |
| --- | --- | --- | --- | --- |
| 3 | 2 | 1 | 1 | 0.33 |

**Prior said:** 100 - contribution guide + code of conduct + open tracker; Apache-2.0; pushed 9d ago; 110 stars - one PR is visible to the maintainers; issue tracker open.

**Contribution guide:** CONTRIBUTING.md present; issues enabled, three open

**Why this probability:** Same shape as LPDAAC: a team-maintained notebook collection for GEDI data products. Three open issues exist but the merge stream is one PR per quarter from one author. The realistic contribution is a tutorial for a workflow the team has not covered, offered as a proposal first.

### 13. nasa/bingo - Process without capacity

Prior score **94** (tier A, rank 7) · documented · Apache License 2.0 · pushed 4 d before the capture · 75 ★

| Open issues | Open PRs | Merged, 90 d | Distinct authors | Dispatch |
| --- | --- | --- | --- | --- |
| 5 | 1 | 1 | 1 | 0.5 |

**Prior said:** 94 - contribution guide + open tracker, no code of conduct; Apache-2.0; pushed 4d ago; 75 stars - one PR is visible to the maintainers; issue tracker open.

**Contribution guide:** CONTRIBUTING.md, code of conduct, governance - the full set, on a 75-star Python tool

**Why this probability:** The best paperwork in the cohort attached to the thinnest capacity: one person merged one PR in 90 days. This is what 'open to contributions' looks like when the maintainer has moved on to other work - the documentation still invites you, nobody is reading it. Do not mistake a complete CONTRIBUTING.md for an active reviewer.

### 14. nasa/VITALS - PR-only, too small to read

Prior score **92** (tier A, rank 13) · open · Apache License 2.0 · pushed 37 d before the capture · 61 ★

> This repository provides Python Jupyter notebook examples to help users work with VSWIR and TIR data from the EMIT and ECOSTRESS missions.

| Open issues | Open PRs | Merged, 90 d | Distinct authors | Dispatch |
| --- | --- | --- | --- | --- |
| 0 | 0 | 3 | 2 | 1.0 |

**Prior said:** 92 - contribution guide + code of conduct + open tracker; Apache-2.0; pushed 37d ago; 61 stars - one PR is visible to the maintainers; issue tracker open.

**Contribution guide:** CONTRIBUTING.md present; issues enabled but empty

**Why this probability:** A perfect dispatch ratio built on three merges with no open PRs - which says nothing at all at that sample size. Two authors, no issue queue. Any contribution is a proposal you write yourself, reviewed by whoever is on the Earthdata visualisation team that week.

### 15. nasa/openmct - Skip: queue exceeds capacity

Prior score **67** (tier B, rank 96) · documented · Other · pushed 4 d before the capture · 13234 ★

> A web based mission control framework.

| Open issues | Open PRs | Merged, 90 d | Distinct authors | Dispatch |
| --- | --- | --- | --- | --- |
| 40 | 60 | 10 | 3 | 0.14 |

**Prior said:** 67 - contribution guide + open tracker, no code of conduct; GitHub 'Other' - unclassified, needs manual reading; pushed 4d ago; 13234 stars - large project, PR competes with a backlog; issue tracker open.

**Contribution guide:** CONTRIBUTING.md present; issues enabled; licence reported by GitHub as 'Other' (unclassified)

**Why this probability:** The most instructive negative result. 13,234 stars, forty open issues, sixty open pull requests, ten merges in 90 days from three people. Inflow is six times the outflow: a new PR joins a queue it will probably die in, and the licence is GitHub's unclassified 'Other' on top. Stars measure attention, not capacity - this repository is the proof, and it is why the fit component deliberately penalises very large projects.

## Where the prior was wrong

The gap between the two orders is the useful part of this document. Every one
of these was invisible to the dataset and visible on the page.

| Repository | Prior rank | Measured rank | What the data could not see |
| --- | --- | --- | --- |
| [nasa/LPDAAC-Data-Resources](https://github.com/nasa/LPDAAC-Data-Resources) | 1 | 11 | Scored 100 on process and pushed two days ago, but the tracker has zero issues: the highest score in the dataset belongs to a repository with no conversation to join. |
| [nasa/GEDI-Data-Resources](https://github.com/nasa/GEDI-Data-Resources) | 2 | 12 | Scored 100 like its sibling: 'open' is a documentary fact about a guide and a tracker flag, not an activity measure. One merge per quarter from one account. |
| [nasa/bingo](https://github.com/nasa/bingo) | 7 | 13 | The only repository here with guide, conduct *and* governance, and one merged PR per quarter: process is not capacity. |
| [nasa/mmt](https://github.com/nasa/mmt) | 5 | 8 | Prior put it fifth on recency and licence; the page shows 18 open PRs against 16 merges, so the queue never shrinks. Recency of the default branch hides review latency. |
| [nasa/gesdisc-meditor](https://github.com/nasa/gesdisc-meditor) | 15 | 10 | 20 open issues against 2 merges in 90 days — issues accumulate faster than they close, so a new issue is a long wait. |
| [nasa/fpp](https://github.com/nasa/fpp) | 12 | 6 | Six places better than the prior: 45 merges against 3 open PRs is the best dispatch in the cohort, and only the page could show it. |
| [nasa/cFE](https://github.com/nasa/cFE) | 21 | 9 | Thirteen places better on throughput (34 merges) — but 41 open PRs is the backlog the prior's fit penalty was reaching for, arrived at by accident rather than by measurement. |
| [nasa/fprime](https://github.com/nasa/fprime) | 18 | 5 | Prior penalised 11,905 stars as 'a large project with a backlog'; measured, it merges 48 PRs a quarter from 19 people. It is large and staffed, which the star count cannot distinguish. |
| [nasa/terra-ui-components](https://github.com/nasa/terra-ui-components) | 16 | 1 | 42 merges in 90 days — the busiest reviewer in the cohort sat at #16 because it is a small repository with 11 stars, and the fit component reads small as low-signal. |
| [nasa/spacewasm](https://github.com/nasa/spacewasm) | 20 | 4 | 1,637 stars but 47 merges and 10 authors: large did not mean slow here, which is why the fit penalty is a weak component. |
| [nasa/openmct](https://github.com/nasa/openmct) | 96 | 15 | 13,234 stars and a complete guide, yet 60 open PRs against 10 merges — capacity collapses at this scale and no field in the dataset records it. |

## Top 40 by score

✔ = page-level verification, see above. Everything else is the model talking.

| # | Repository | Tier | Score | Status | Licence | Last push | ★ | Language |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | [nasa/LPDAAC-Data-Resources](https://github.com/nasa/LPDAAC-Data-Resources) ✔ | A | **100** | open | Apache 2.0 | 2 d | 81 | Jupyter Notebook |
| 2 | [nasa/GEDI-Data-Resources](https://github.com/nasa/GEDI-Data-Resources) ✔ | A | **100** | open | Apache 2.0 | 9 d | 110 | Jupyter Notebook |
| 3 | [nasa/ncompare](https://github.com/nasa/ncompare) ✔ | A | **96** | open | Apache 2.0 | 27 d | 34 | Python |
| 4 | [nasa/cFS](https://github.com/nasa/cFS) ✔ | A | **95** | open | Apache 2.0 | 0 d | 1597 | C |
| 5 | [nasa/mmt](https://github.com/nasa/mmt) ✔ | A | **94** | documented | Apache 2.0 | 2 d | 105 | JavaScript |
| 6 | [nasa/Common-Metadata-Repository](https://github.com/nasa/Common-Metadata-Repository) ✔ | A | **94** | documented | Apache 2.0 | 2 d | 403 | Clojure |
| 7 | [nasa/bingo](https://github.com/nasa/bingo) ✔ | A | **94** | documented | Apache 2.0 | 4 d | 75 | Python |
| 8 | [nasa/MD](https://github.com/nasa/MD) | A | **94** | documented | Apache 2.0 | 10 d | 26 | C |
| 9 | [nasa/DS](https://github.com/nasa/DS) | A | **94** | documented | Apache 2.0 | 10 d | 51 | C |
| 10 | [nasa/CS](https://github.com/nasa/CS) | A | **94** | documented | Apache 2.0 | 11 d | 39 | C |
| 11 | [nasa/HS](https://github.com/nasa/HS) | A | **94** | documented | Apache 2.0 | 11 d | 48 | C |
| 12 | [nasa/fpp](https://github.com/nasa/fpp) ✔ | A | **94** | documented | Apache 2.0 | 11 d | 125 | Scala |
| 13 | [nasa/VITALS](https://github.com/nasa/VITALS) ✔ | A | **92** | open | Apache 2.0 | 37 d | 61 | Jupyter Notebook |
| 14 | [nasa/AppEEARS-Data-Resources](https://github.com/nasa/AppEEARS-Data-Resources) | A | **92** | open | Apache 2.0 | 53 d | 38 | Jupyter Notebook |
| 15 | [nasa/gesdisc-meditor](https://github.com/nasa/gesdisc-meditor) ✔ | A | **91** | documented | MIT | 2 d | 8 | TypeScript |
| 16 | [nasa/terra-ui-components](https://github.com/nasa/terra-ui-components) ✔ | A | **91** | documented | MIT | 2 d | 11 | TypeScript |
| 17 | [nasa/sample_lib](https://github.com/nasa/sample_lib) | A | **91** | documented | Apache 2.0 | 4 d | 12 | C |
| 18 | [nasa/fprime](https://github.com/nasa/fprime) ✔ | A | **90** | open | Apache 2.0 | 0 d | 11905 | C++ |
| 19 | [nasa/LC](https://github.com/nasa/LC) | A | **90** | documented | Apache 2.0 | 19 d | 36 | C |
| 20 | [nasa/spacewasm](https://github.com/nasa/spacewasm) ✔ | A | **89** | documented | Apache 2.0 | 4 d | 1637 | Rust |
| 21 | [nasa/cFE](https://github.com/nasa/cFE) ✔ | A | **89** | documented | Apache 2.0 | 5 d | 535 | C |
| 22 | [nasa/osal](https://github.com/nasa/osal) | A | **89** | documented | Apache 2.0 | 5 d | 682 | C |
| 23 | [nasa/stitchee](https://github.com/nasa/stitchee) | A | **87** | documented | Apache 2.0 | 16 d | 10 | Python |
| 24 | [nasa/batchee](https://github.com/nasa/batchee) | A | **87** | documented | Apache 2.0 | 19 d | 6 | Python |
| 25 | [nasa/SC](https://github.com/nasa/SC) | A | **86** | documented | Apache 2.0 | 31 d | 48 | C |
| 26 | [nasa/CF](https://github.com/nasa/CF) | A | **86** | documented | Apache 2.0 | 31 d | 123 | C |
| 27 | [nasa/HK](https://github.com/nasa/HK) | A | **86** | documented | Apache 2.0 | 33 d | 44 | C |
| 28 | [nasa/FM](https://github.com/nasa/FM) | A | **86** | documented | Apache 2.0 | 33 d | 47 | C |
| 29 | [nasa/sch_lab](https://github.com/nasa/sch_lab) | A | **86** | documented | Apache 2.0 | 34 d | 22 | C |
| 30 | [nasa/to_lab](https://github.com/nasa/to_lab) | A | **86** | documented | Apache 2.0 | 34 d | 28 | C |
| 31 | [nasa/elf2cfetbl](https://github.com/nasa/elf2cfetbl) | A | **86** | documented | Apache 2.0 | 34 d | 28 | C |
| 32 | [nasa/ci_lab](https://github.com/nasa/ci_lab) | A | **86** | documented | Apache 2.0 | 34 d | 30 | C |
| 33 | [nasa/sample_app](https://github.com/nasa/sample_app) | A | **86** | documented | Apache 2.0 | 34 d | 70 | C |
| 34 | [nasa/PSP](https://github.com/nasa/PSP) | A | **86** | documented | Apache 2.0 | 34 d | 84 | C |
| 35 | [nasa/cFS-GroundSystem](https://github.com/nasa/cFS-GroundSystem) | A | **86** | documented | Apache 2.0 | 34 d | 111 | Python |
| 36 | [nasa/MM](https://github.com/nasa/MM) | A | **86** | documented | Apache 2.0 | 52 d | 35 | C |
| 37 | [nasa/harmony-casper](https://github.com/nasa/harmony-casper) | A | **85** | documented | Apache 2.0 | 0 d | 1 | Python |
| 38 | [nasa/oceandata-notebooks](https://github.com/nasa/oceandata-notebooks) | A | **83** | open | Other | 5 d | 24 | Jupyter Notebook |
| 39 | [nasa/tblCRCTool](https://github.com/nasa/tblCRCTool) | A | **83** | documented | Apache 2.0 | 34 d | 16 | C |
| 40 | [nasa/materialite](https://github.com/nasa/materialite) | A | **83** | documented | Apache 2.0 | 54 d | 16 | Python |

## Tier A — best odds: process published, licence clear, recently pushed, right size

45 repositories.

| # | Repository | Tier | Score | Status | Licence | Last push | ★ | Language |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | [nasa/LPDAAC-Data-Resources](https://github.com/nasa/LPDAAC-Data-Resources) ✔ | A | **100** | open | Apache 2.0 | 2 d | 81 | Jupyter Notebook |
| 2 | [nasa/GEDI-Data-Resources](https://github.com/nasa/GEDI-Data-Resources) ✔ | A | **100** | open | Apache 2.0 | 9 d | 110 | Jupyter Notebook |
| 3 | [nasa/ncompare](https://github.com/nasa/ncompare) ✔ | A | **96** | open | Apache 2.0 | 27 d | 34 | Python |
| 4 | [nasa/cFS](https://github.com/nasa/cFS) ✔ | A | **95** | open | Apache 2.0 | 0 d | 1597 | C |
| 5 | [nasa/mmt](https://github.com/nasa/mmt) ✔ | A | **94** | documented | Apache 2.0 | 2 d | 105 | JavaScript |
| 6 | [nasa/Common-Metadata-Repository](https://github.com/nasa/Common-Metadata-Repository) ✔ | A | **94** | documented | Apache 2.0 | 2 d | 403 | Clojure |
| 7 | [nasa/bingo](https://github.com/nasa/bingo) ✔ | A | **94** | documented | Apache 2.0 | 4 d | 75 | Python |
| 8 | [nasa/MD](https://github.com/nasa/MD) | A | **94** | documented | Apache 2.0 | 10 d | 26 | C |
| 9 | [nasa/DS](https://github.com/nasa/DS) | A | **94** | documented | Apache 2.0 | 10 d | 51 | C |
| 10 | [nasa/CS](https://github.com/nasa/CS) | A | **94** | documented | Apache 2.0 | 11 d | 39 | C |
| 11 | [nasa/HS](https://github.com/nasa/HS) | A | **94** | documented | Apache 2.0 | 11 d | 48 | C |
| 12 | [nasa/fpp](https://github.com/nasa/fpp) ✔ | A | **94** | documented | Apache 2.0 | 11 d | 125 | Scala |
| 13 | [nasa/VITALS](https://github.com/nasa/VITALS) ✔ | A | **92** | open | Apache 2.0 | 37 d | 61 | Jupyter Notebook |
| 14 | [nasa/AppEEARS-Data-Resources](https://github.com/nasa/AppEEARS-Data-Resources) | A | **92** | open | Apache 2.0 | 53 d | 38 | Jupyter Notebook |
| 15 | [nasa/gesdisc-meditor](https://github.com/nasa/gesdisc-meditor) ✔ | A | **91** | documented | MIT | 2 d | 8 | TypeScript |
| 16 | [nasa/terra-ui-components](https://github.com/nasa/terra-ui-components) ✔ | A | **91** | documented | MIT | 2 d | 11 | TypeScript |
| 17 | [nasa/sample_lib](https://github.com/nasa/sample_lib) | A | **91** | documented | Apache 2.0 | 4 d | 12 | C |
| 18 | [nasa/fprime](https://github.com/nasa/fprime) ✔ | A | **90** | open | Apache 2.0 | 0 d | 11905 | C++ |
| 19 | [nasa/LC](https://github.com/nasa/LC) | A | **90** | documented | Apache 2.0 | 19 d | 36 | C |
| 20 | [nasa/spacewasm](https://github.com/nasa/spacewasm) ✔ | A | **89** | documented | Apache 2.0 | 4 d | 1637 | Rust |
| 21 | [nasa/cFE](https://github.com/nasa/cFE) ✔ | A | **89** | documented | Apache 2.0 | 5 d | 535 | C |
| 22 | [nasa/osal](https://github.com/nasa/osal) | A | **89** | documented | Apache 2.0 | 5 d | 682 | C |
| 23 | [nasa/stitchee](https://github.com/nasa/stitchee) | A | **87** | documented | Apache 2.0 | 16 d | 10 | Python |
| 24 | [nasa/batchee](https://github.com/nasa/batchee) | A | **87** | documented | Apache 2.0 | 19 d | 6 | Python |
| 25 | [nasa/SC](https://github.com/nasa/SC) | A | **86** | documented | Apache 2.0 | 31 d | 48 | C |
| 26 | [nasa/CF](https://github.com/nasa/CF) | A | **86** | documented | Apache 2.0 | 31 d | 123 | C |
| 27 | [nasa/HK](https://github.com/nasa/HK) | A | **86** | documented | Apache 2.0 | 33 d | 44 | C |
| 28 | [nasa/FM](https://github.com/nasa/FM) | A | **86** | documented | Apache 2.0 | 33 d | 47 | C |
| 29 | [nasa/sch_lab](https://github.com/nasa/sch_lab) | A | **86** | documented | Apache 2.0 | 34 d | 22 | C |
| 30 | [nasa/to_lab](https://github.com/nasa/to_lab) | A | **86** | documented | Apache 2.0 | 34 d | 28 | C |
| 31 | [nasa/elf2cfetbl](https://github.com/nasa/elf2cfetbl) | A | **86** | documented | Apache 2.0 | 34 d | 28 | C |
| 32 | [nasa/ci_lab](https://github.com/nasa/ci_lab) | A | **86** | documented | Apache 2.0 | 34 d | 30 | C |
| 33 | [nasa/sample_app](https://github.com/nasa/sample_app) | A | **86** | documented | Apache 2.0 | 34 d | 70 | C |
| 34 | [nasa/PSP](https://github.com/nasa/PSP) | A | **86** | documented | Apache 2.0 | 34 d | 84 | C |
| 35 | [nasa/cFS-GroundSystem](https://github.com/nasa/cFS-GroundSystem) | A | **86** | documented | Apache 2.0 | 34 d | 111 | Python |
| 36 | [nasa/MM](https://github.com/nasa/MM) | A | **86** | documented | Apache 2.0 | 52 d | 35 | C |
| 37 | [nasa/harmony-casper](https://github.com/nasa/harmony-casper) | A | **85** | documented | Apache 2.0 | 0 d | 1 | Python |
| 38 | [nasa/oceandata-notebooks](https://github.com/nasa/oceandata-notebooks) | A | **83** | open | Other | 5 d | 24 | Jupyter Notebook |
| 39 | [nasa/tblCRCTool](https://github.com/nasa/tblCRCTool) | A | **83** | documented | Apache 2.0 | 34 d | 16 | C |
| 40 | [nasa/materialite](https://github.com/nasa/materialite) | A | **83** | documented | Apache 2.0 | 54 d | 16 | Python |
| 41 | [nasa/ECOSTRESS-Data-Resources](https://github.com/nasa/ECOSTRESS-Data-Resources) | A | **83** | open | Apache 2.0 | 91 d | 49 | Jupyter Notebook |
| 42 | [nasa/harmony-filtering-service](https://github.com/nasa/harmony-filtering-service) | A | **81** | documented | Apache 2.0 | 26 d | 1 | Python |
| 43 | [nasa/apod-api](https://github.com/nasa/apod-api) | A | **81** | documented | Apache 2.0 | 55 d | 1102 | Python |
| 44 | [nasa/delta](https://github.com/nasa/delta) | A | **81** | documented | Apache 2.0 | 61 d | 231 | Python |
| 45 | [nasa/cea](https://github.com/nasa/cea) | A | **81** | documented | Apache 2.0 | 61 d | 239 | Fortran |

## Tier B — good odds, one defect (no conduct policy, larger project, or slower cadence)

53 repositories.

| # | Repository | Tier | Score | Status | Licence | Last push | ★ | Language |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | [nasa/cumulus](https://github.com/nasa/cumulus) | B | **77** | documented | Other | 1 d | 305 | JavaScript |
| 2 | [nasa/hds-core](https://github.com/nasa/hds-core) | B | **77** | documented | Other | 2 d | 21 | JavaScript |
| 3 | [nasa/ziggy](https://github.com/nasa/ziggy) | B | **77** | documented | Other | 4 d | 31 | Java |
| 4 | [nasa/cmr-opensearch](https://github.com/nasa/cmr-opensearch) | B | **77** | documented | Other | 5 d | 28 | Ruby |
| 5 | [nasa/harmony-py](https://github.com/nasa/harmony-py) | B | **77** | documented | Other | 6 d | 73 | Python |
| 6 | [nasa/fmdtools](https://github.com/nasa/fmdtools) | B | **77** | documented | Other | 9 d | 61 | HTML |
| 7 | [nasa/trick](https://github.com/nasa/trick) | B | **77** | documented | Other | 9 d | 186 | C++ |
| 8 | [nasa/CryptoLib](https://github.com/nasa/CryptoLib) | B | **77** | documented | Other | 11 d | 177 | C |
| 9 | [nasa/hermes](https://github.com/nasa/hermes) | B | **76** | silent | Apache 2.0 | 4 d | 62 | TypeScript |
| 10 | [nasa/SBN](https://github.com/nasa/SBN) | B | **76** | silent | Apache 2.0 | 5 d | 46 | C |
| 11 | [nasa/fprime-tools](https://github.com/nasa/fprime-tools) | B | **76** | silent | Apache 2.0 | 6 d | 39 | Python |
| 12 | [nasa/EdsLib](https://github.com/nasa/EdsLib) | B | **76** | silent | Apache 2.0 | 6 d | 42 | C |
| 13 | [nasa/fprime-gds](https://github.com/nasa/fprime-gds) | B | **76** | silent | Apache 2.0 | 10 d | 50 | Python |
| 14 | [nasa/cml](https://github.com/nasa/cml) | B | **74** | documented | Other | 2 d | 17 | C++ |
| 15 | [nasa/earthdata-varinfo](https://github.com/nasa/earthdata-varinfo) | B | **74** | documented | Other | 4 d | 12 | Python |
| 16 | [nasa/esdis-services-governance-model](https://github.com/nasa/esdis-services-governance-model) | B | **74** | documented | Other | 6 d | 5 | SCSS |
| 17 | [nasa/harmony-trajectory-subsetter](https://github.com/nasa/harmony-trajectory-subsetter) | B | **74** | documented | Other | 6 d | 5 | C++ |
| 18 | [nasa/harmony-browse-image-generator](https://github.com/nasa/harmony-browse-image-generator) | B | **74** | documented | Other | 6 d | 9 | Python |
| 19 | [nasa/cfs-cosmos-plugin](https://github.com/nasa/cfs-cosmos-plugin) | B | **74** | documented | Other | 9 d | 5 | Python |
| 20 | [nasa/cumulus-api](https://github.com/nasa/cumulus-api) | B | **74** | documented | Other | 12 d | 16 | HTML |
| 21 | [nasa/wavepool](https://github.com/nasa/wavepool) | B | **73** | silent | Apache 2.0 | 4 d | 9 | Rust |
| 22 | [nasa/fprime-examples](https://github.com/nasa/fprime-examples) | B | **73** | silent | Apache 2.0 | 6 d | 10 | C++ |
| 23 | [nasa/opera-sds-pge](https://github.com/nasa/opera-sds-pge) | B | **73** | silent | Apache 2.0 | 11 d | 18 | Python |
| 24 | [nasa/cumulus-dashboard](https://github.com/nasa/cumulus-dashboard) | B | **73** | documented | Other | 20 d | 69 | JavaScript |
| 25 | [nasa/MXMCPy](https://github.com/nasa/MXMCPy) | B | **73** | documented | Other | 23 d | 23 | Python |
| 26 | [nasa/LHASA](https://github.com/nasa/LHASA) | B | **73** | documented | Other | 30 d | 82 | Python |
| 27 | [nasa/COTS-Star-Tracker](https://github.com/nasa/COTS-Star-Tracker) | B | **72** | silent | BSD 3-Clause "New" or "Revised" | 3 d | 128 | Python |
| 28 | [nasa/OnAIR](https://github.com/nasa/OnAIR) | B | **72** | documented | none | 4 d | 111 | Python |
| 29 | [nasa/earthdata-search](https://github.com/nasa/earthdata-search) | B | **72** | documented | Other | 4 d | 828 | JavaScript |
| 30 | [nasa/nos3](https://github.com/nasa/nos3) | B | **72** | documented | Other | 10 d | 674 | C |
| 31 | [nasa/GMAT](https://github.com/nasa/GMAT) | B | **72** | silent | Apache 2.0 | 19 d | 159 | C++ |
| 32 | [nasa/HDTN](https://github.com/nasa/HDTN) | B | **72** | silent | Apache 2.0 | 26 d | 151 | C++ |
| 33 | [nasa/ogma](https://github.com/nasa/ogma) | B | **71** | silent | Apache 2.0 | 7 d | 594 | Haskell |
| 34 | [nasa/cmr-graphql](https://github.com/nasa/cmr-graphql) | B | **70** | documented | Other | 16 d | 18 | JavaScript |
| 35 | [nasa/cumulus-ecs-task](https://github.com/nasa/cumulus-ecs-task) | B | **70** | documented | Other | 23 d | 6 | JavaScript |
| 36 | [nasa/cumulus-message-adapter](https://github.com/nasa/cumulus-message-adapter) | B | **70** | documented | Other | 27 d | 12 | Python |
| 37 | [nasa/cumulus-message-adapter-js](https://github.com/nasa/cumulus-message-adapter-js) | B | **70** | documented | Other | 30 d | 5 | JavaScript |
| 38 | [nasa/harmony-autotester](https://github.com/nasa/harmony-autotester) | B | **68** | documented | Other | 2 d | 1 | Python |
| 39 | [nasa/earthdata-hashdiff](https://github.com/nasa/earthdata-hashdiff) | B | **68** | documented | Other | 5 d | 2 | Python |
| 40 | [nasa/esdis-data-catalog](https://github.com/nasa/esdis-data-catalog) | B | **68** | documented | Other | 5 d | 2 | TypeScript |
| 41 | [nasa/harmony-regridding-service](https://github.com/nasa/harmony-regridding-service) | B | **68** | documented | Other | 6 d | 0 | Python |
| 42 | [nasa/harmony-metadata-annotator](https://github.com/nasa/harmony-metadata-annotator) | B | **68** | documented | Other | 6 d | 0 | Python |
| 43 | [nasa/harmony-SMAP-L2-gridding-service](https://github.com/nasa/harmony-SMAP-L2-gridding-service) | B | **68** | documented | Other | 6 d | 1 | Python |
| 44 | [nasa/harmony-variable-fan-out](https://github.com/nasa/harmony-variable-fan-out) | B | **68** | documented | Other | 6 d | 1 | Python |
| 45 | [nasa/harmony-swath-projector](https://github.com/nasa/harmony-swath-projector) | B | **68** | documented | Other | 6 d | 4 | Python |
| 46 | [nasa/pvslib](https://github.com/nasa/pvslib) | B | **68** | documented | none | 17 d | 317 | Common Lisp |
| 47 | [nasa/gesdisc-tutorials](https://github.com/nasa/gesdisc-tutorials) | B | **68** | documented | none | 26 d | 99 | Jupyter Notebook |
| 48 | [nasa/python_cmr](https://github.com/nasa/python_cmr) | B | **68** | silent | MIT | 37 d | 29 | Python |
| 49 | [nasa/muscat](https://github.com/nasa/muscat) | B | **68** | silent | Apache 2.0 | 41 d | 35 | MATLAB |
| 50 | [nasa/AppEEARS-QGIS-Plugin](https://github.com/nasa/AppEEARS-QGIS-Plugin) | B | **68** | documented | Apache 2.0 | 91 d | 3 | Python |
| 51 | [nasa/openmct](https://github.com/nasa/openmct) ✔ | B | **67** | documented | Other | 4 d | 13234 | JavaScript |
| 52 | [nasa/PWOM](https://github.com/nasa/PWOM) | B | **67** | silent | Apache 2.0 | 6 d | 2 | Fortran |
| 53 | [nasa/Kamodo-core](https://github.com/nasa/Kamodo-core) | B | **66** | documented | Other | 45 d | 7 | Python |

## Tier C — workable but expect friction

64 repositories.

| # | Repository | Tier | Score | Status | Licence | Last push | ★ | Language |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | [nasa/virgo](https://github.com/nasa/virgo) | C | **65** | documented | none | 25 d | 5 | Python |
| 2 | [nasa/opera-sds](https://github.com/nasa/opera-sds) | C | **65** | silent | Apache 2.0 | 31 d | 15 | HTML |
| 3 | [nasa/ASTER-Data-Resources](https://github.com/nasa/ASTER-Data-Resources) | C | **65** | silent | Apache 2.0 | 37 d | 8 | Jupyter Notebook |
| 4 | [nasa/opera-sds-bach-api](https://github.com/nasa/opera-sds-bach-api) | C | **65** | silent | Apache 2.0 | 41 d | 6 | Python |
| 5 | [nasa/edsc-smart-handoffs](https://github.com/nasa/edsc-smart-handoffs) | C | **64** | documented | Other | 20 d | 4 | JavaScript |
| 6 | [nasa/harmony-maskfill](https://github.com/nasa/harmony-maskfill) | C | **64** | documented | Other | 27 d | 1 | Python |
| 7 | [nasa/harmony-opendap-subsetter](https://github.com/nasa/harmony-opendap-subsetter) | C | **64** | documented | Other | 27 d | 3 | Python |
| 8 | [nasa/OSDR_Skills](https://github.com/nasa/OSDR_Skills) | C | **63** | documented | none | 12 d | 1 | Not specified |
| 9 | [nasa/openmct-build](https://github.com/nasa/openmct-build) | C | **63** | documented | none | 12 d | 2 | TypeScript |
| 10 | [nasa/opera-sds-ops](https://github.com/nasa/opera-sds-ops) | C | **63** | silent | Apache 2.0 | 17 d | 3 | HTML |
| 11 | [nasa/MODIS-VIIRS-Data-Resources](https://github.com/nasa/MODIS-VIIRS-Data-Resources) | C | **63** | silent | Apache 2.0 | 23 d | 3 | Jupyter Notebook |
| 12 | [nasa/GHRC-PyLOT](https://github.com/nasa/GHRC-PyLOT) | C | **63** | silent | Apache 2.0 | 24 d | 1 | Python |
| 13 | [nasa/opera-sds-bach-ui](https://github.com/nasa/opera-sds-bach-ui) | C | **63** | silent | Apache 2.0 | 30 d | 3 | JavaScript |
| 14 | [nasa/scrub](https://github.com/nasa/scrub) | C | **63** | silent | Apache 2.0 | 61 d | 50 | Python |
| 15 | [nasa/open-science-tools](https://github.com/nasa/open-science-tools) | C | **63** | open | Other | 91 d | 15 | Jupyter Notebook |
| 16 | [nasa/opera-sds-pcm](https://github.com/nasa/opera-sds-pcm) | C | **60** | closed | Apache 2.0 | 1 d | 31 | Python |
| 17 | [nasa/GeneLab-Training](https://github.com/nasa/GeneLab-Training) | C | **60** | silent | GNU General Public v3.0 | 38 d | 53 | HTML |
| 18 | [nasa/AMMPER](https://github.com/nasa/AMMPER) | C | **60** | documented | Other | 41 d | 2 | Python |
| 19 | [nasa/earthdata-download](https://github.com/nasa/earthdata-download) | C | **60** | documented | Other | 91 d | 62 | TypeScript |
| 20 | [nasa/SMCPy](https://github.com/nasa/SMCPy) | C | **60** | documented | Other | 122 d | 138 | Python |
| 21 | [nasa/TrickHLA](https://github.com/nasa/TrickHLA) | C | **59** | silent | Other | 2 d | 81 | C++ |
| 22 | [nasa/Plot3D_utilities](https://github.com/nasa/Plot3D_utilities) | C | **59** | silent | Other | 4 d | 55 | Jupyter Notebook |
| 23 | [nasa/harmony](https://github.com/nasa/harmony) | C | **59** | silent | Other | 4 d | 98 | TypeScript |
| 24 | [nasa/cmr-stac](https://github.com/nasa/cmr-stac) | C | **59** | silent | Other | 5 d | 67 | TypeScript |
| 25 | [nasa/HyperCP](https://github.com/nasa/HyperCP) | C | **59** | silent | Other | 12 d | 53 | Python |
| 26 | [nasa/Kamodo](https://github.com/nasa/Kamodo) | C | **59** | silent | Other | 12 d | 60 | Jupyter Notebook |
| 27 | [nasa/vscode-pvs](https://github.com/nasa/vscode-pvs) | C | **59** | silent | Other | 13 d | 54 | TypeScript |
| 28 | [nasa/Earthdata-DUCS](https://github.com/nasa/Earthdata-DUCS) | C | **59** | documented | none | 24 d | 3 | Not specified |
| 29 | [nasa/harmony-compositor-service](https://github.com/nasa/harmony-compositor-service) | C | **59** | silent | Apache 2.0 | 34 d | 0 | Not specified |
| 30 | [nasa/Cumulus-API-Python](https://github.com/nasa/Cumulus-API-Python) | C | **59** | silent | Apache 2.0 | 41 d | 1 | Python |
| 31 | [nasa/api-docs](https://github.com/nasa/api-docs) | C | **59** | documented | none | 55 d | 561 | SCSS |
| 32 | [nasa/harmony-gdal-adapter](https://github.com/nasa/harmony-gdal-adapter) | C | **56** | silent | Other | 6 d | 6 | Python |
| 33 | [nasa/koviz](https://github.com/nasa/koviz) | C | **55** | silent | Other | 17 d | 31 | C++ |
| 34 | [nasa/jeod](https://github.com/nasa/jeod) | C | **55** | silent | Other | 19 d | 52 | C++ |
| 35 | [nasa/IDF](https://github.com/nasa/IDF) | C | **55** | silent | Other | 23 d | 92 | C++ |
| 36 | [nasa/SROMPy](https://github.com/nasa/SROMPy) | C | **55** | silent | Other | 30 d | 49 | Python |
| 37 | [nasa/monitoring](https://github.com/nasa/monitoring) | C | **55** | gated | Apache 2.0 | 46 d | 1 | Python |
| 38 | [nasa/AI4LS](https://github.com/nasa/AI4LS) | C | **54** | silent | none | 1 d | 36 | Jupyter Notebook |
| 39 | [nasa/earthdata-mcp](https://github.com/nasa/earthdata-mcp) | C | **54** | silent | none | 2 d | 48 | Python |
| 40 | [nasa/ASDC_Data_and_User_Services](https://github.com/nasa/ASDC_Data_and_User_Services) | C | **54** | silent | none | 2 d | 51 | Jupyter Notebook |
| 41 | [nasa/cpr](https://github.com/nasa/cpr) | C | **54** | silent | none | 4 d | 20 | OCaml |
| 42 | [nasa/Open-Source-Catalog](https://github.com/nasa/Open-Source-Catalog) | C | **54** | silent | none | 5 d | 352 | Not specified |
| 43 | [nasa/coda](https://github.com/nasa/coda) | C | **54** | silent | none | 6 d | 21 | TypeScript |
| 44 | [nasa/GFR](https://github.com/nasa/GFR) | C | **54** | silent | none | 6 d | 76 | Fortran |
| 45 | [nasa/GeneLab_Data_Processing](https://github.com/nasa/GeneLab_Data_Processing) | C | **54** | silent | none | 6 d | 136 | Jupyter Notebook |
| 46 | [nasa/OSDR_Data_Curation](https://github.com/nasa/OSDR_Data_Curation) | C | **54** | silent | none | 11 d | 29 | Not specified |
| 47 | [nasa/tvsio](https://github.com/nasa/tvsio) | C | **52** | silent | Other | 19 d | 7 | C |
| 48 | [nasa/harmony-service-example](https://github.com/nasa/harmony-service-example) | C | **52** | silent | Other | 20 d | 5 | Python |
| 49 | [nasa/aegis](https://github.com/nasa/aegis) | C | **51** | silent | none | 1 d | 14 | TypeScript |
| 50 | [nasa/harmony-regression-tests](https://github.com/nasa/harmony-regression-tests) | C | **51** | silent | none | 2 d | 8 | Jupyter Notebook |
| 51 | [nasa/kms](https://github.com/nasa/kms) | C | **51** | silent | none | 5 d | 5 | JavaScript |
| 52 | [nasa/GeneLab_AmpliconSeq_Workflow](https://github.com/nasa/GeneLab_AmpliconSeq_Workflow) | C | **51** | silent | none | 10 d | 11 | R |
| 53 | [nasa/opera-sds-lambdas](https://github.com/nasa/opera-sds-lambdas) | C | **51** | closed | Apache 2.0 | 12 d | 4 | Python |
| 54 | [nasa/progpy](https://github.com/nasa/progpy) | C | **51** | silent | Other | 37 d | 140 | Python |
| 55 | [nasa/UQPCE](https://github.com/nasa/UQPCE) | C | **51** | silent | Other | 39 d | 71 | Python |
| 56 | [nasa/pyrefine](https://github.com/nasa/pyrefine) | C | **51** | silent | Other | 45 d | 28 | Python |
| 57 | [nasa/DTNME](https://github.com/nasa/DTNME) | C | **51** | silent | Other | 46 d | 25 | C++ |
| 58 | [nasa/svrstormsig](https://github.com/nasa/svrstormsig) | C | **51** | silent | Other | 46 d | 30 | Python |
| 59 | [nasa/condor](https://github.com/nasa/condor) | C | **51** | silent | Other | 47 d | 64 | Python |
| 60 | [nasa/cape](https://github.com/nasa/cape) | C | **51** | silent | Other | 51 d | 36 | Python |
| 61 | [nasa/NDAS](https://github.com/nasa/NDAS) | C | **51** | silent | Other | 54 d | 110 | LabVIEW |
| 62 | [nasa/harmony-cicd-tools](https://github.com/nasa/harmony-cicd-tools) | C | **50** | silent | Other | 4 d | 0 | Shell |
| 63 | [nasa/PLEXIL-V](https://github.com/nasa/PLEXIL-V) | C | **50** | silent | none | 23 d | 20 | Python |
| 64 | [nasa/CARA_Analysis_Tools](https://github.com/nasa/CARA_Analysis_Tools) | C | **50** | silent | none | 24 d | 113 | MATLAB |

## Tier D — not worth a first contribution

47 repositories.

| # | Repository | Tier | Score | Status | Licence | Last push | ★ | Language |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | [nasa/pysips](https://github.com/nasa/pysips) | D | **48** | silent | Other | 34 d | 16 | Python |
| 2 | [nasa/prog_server](https://github.com/nasa/prog_server) | D | **48** | silent | Other | 37 d | 11 | Python |
| 3 | [nasa/cumulus-template-deploy](https://github.com/nasa/cumulus-template-deploy) | D | **48** | silent | Other | 45 d | 11 | HCL |
| 4 | [nasa/AmesGCM](https://github.com/nasa/AmesGCM) | D | **46** | silent | none | 33 d | 26 | Fortran |
| 5 | [nasa/ExoMiner](https://github.com/nasa/ExoMiner) | D | **46** | silent | none | 47 d | 137 | Python |
| 6 | [nasa/turbo-design](https://github.com/nasa/turbo-design) | D | **46** | silent | none | 54 d | 113 | Jupyter Notebook |
| 7 | [nasa/GlennOPT](https://github.com/nasa/GlennOPT) | D | **46** | silent | Other | 61 d | 29 | Jupyter Notebook |
| 8 | [nasa/abaverify](https://github.com/nasa/abaverify) | D | **46** | silent | Other | 61 d | 38 | Python |
| 9 | [nasa/gunns](https://github.com/nasa/gunns) | D | **46** | silent | Other | 61 d | 74 | C++ |
| 10 | [nasa/icarous](https://github.com/nasa/icarous) | D | **46** | silent | Other | 61 d | 182 | C |
| 11 | [nasa/uas_standards](https://github.com/nasa/uas_standards) | D | **46** | gated | Apache 2.0 | 122 d | 2 | Python |
| 12 | [nasa/cumulus-gap-detection](https://github.com/nasa/cumulus-gap-detection) | D | **45** | silent | none | 6 d | 2 | Python |
| 13 | [nasa/GeneLab_Metagenomics_Workflow](https://github.com/nasa/GeneLab_Metagenomics_Workflow) | D | **45** | silent | none | 9 d | 0 | Nextflow |
| 14 | [nasa/ExoVista](https://github.com/nasa/ExoVista) | D | **45** | silent | none | 10 d | 2 | Python |
| 15 | [nasa/fprime-actions](https://github.com/nasa/fprime-actions) | D | **45** | silent | none | 12 d | 0 | Python |
| 16 | [nasa/OSDR_Tutorials](https://github.com/nasa/OSDR_Tutorials) | D | **45** | silent | none | 12 d | 2 | Python |
| 17 | [nasa/Second-Generation-Beacon-Performance-Analysis-Test-Tools](https://github.com/nasa/Second-Generation-Beacon-Performance-Analysis-Test-Tools) | D | **43** | silent | none | 47 d | 5 | MATLAB |
| 18 | [nasa/dcapp](https://github.com/nasa/dcapp) | D | **43** | silent | none | 52 d | 13 | C++ |
| 19 | [nasa/pbs4py](https://github.com/nasa/pbs4py) | D | **43** | silent | Other | 61 d | 13 | Python |
| 20 | [nasa/gigatraj](https://github.com/nasa/gigatraj) | D | **42** | silent | Other | 37 d | 2 | C++ |
| 21 | [nasa/TrickFMI](https://github.com/nasa/TrickFMI) | D | **42** | silent | Other | 91 d | 26 | C |
| 22 | [nasa/Mirage.jl](https://github.com/nasa/Mirage.jl) | D | **42** | silent | Other | 122 d | 26 | Julia |
| 23 | [nasa/GeneLab_RNASeq_Workflow](https://github.com/nasa/GeneLab_RNASeq_Workflow) | D | **41** | silent | none | 17 d | 2 | Python |
| 24 | [nasa/tvsio-demo](https://github.com/nasa/tvsio-demo) | D | **41** | silent | none | 19 d | 2 | C |
| 25 | [nasa/DCATUS-Validator](https://github.com/nasa/DCATUS-Validator) | D | **41** | silent | none | 23 d | 3 | Python |
| 26 | [nasa/PolyCARP](https://github.com/nasa/PolyCARP) | D | **41** | silent | none | 61 d | 40 | HTML |
| 27 | [nasa/PRECiSA](https://github.com/nasa/PRECiSA) | D | **41** | silent | none | 61 d | 60 | Haskell |
| 28 | [nasa/Kodiak](https://github.com/nasa/Kodiak) | D | **41** | silent | none | 61 d | 117 | C++ |
| 29 | [nasa/instructions](https://github.com/nasa/instructions) | D | **41** | silent | none | 61 d | 393 | HTML |
| 30 | [nasa/sgdass](https://github.com/nasa/sgdass) | D | **39** | silent | Other | 91 d | 19 | Fortran |
| 31 | [nasa/cfs-commandline-tools](https://github.com/nasa/cfs-commandline-tools) | D | **37** | silent | none | 34 d | 0 | C |
| 32 | [nasa/spotthestation-backend](https://github.com/nasa/spotthestation-backend) | D | **37** | silent | none | 35 d | 0 | Python |
| 33 | [nasa/slr_sam](https://github.com/nasa/slr_sam) | D | **37** | silent | none | 37 d | 0 | Jupyter Notebook |
| 34 | [nasa/nasmat-prepost](https://github.com/nasa/nasmat-prepost) | D | **37** | silent | none | 38 d | 0 | Python |
| 35 | [nasa/madi](https://github.com/nasa/madi) | D | **37** | silent | none | 39 d | 0 | Not specified |
| 36 | [nasa/cape-doc](https://github.com/nasa/cape-doc) | D | **37** | silent | Other | 61 d | 3 | Not specified |
| 37 | [nasa/frost](https://github.com/nasa/frost) | D | **37** | silent | Other | 61 d | 3 | MATLAB |
| 38 | [nasa/pyturbo-aero](https://github.com/nasa/pyturbo-aero) | D | **37** | silent | none | 91 d | 97 | Jupyter Notebook |
| 39 | [nasa/spotthestation](https://github.com/nasa/spotthestation) | D | **37** | silent | none | 122 d | 41 | TypeScript |
| 40 | [nasa/NPSS-Power-System-Library](https://github.com/nasa/NPSS-Power-System-Library) | D | **37** | silent | none | 122 d | 47 | PLSQL |
| 41 | [nasa/automated_testing_interfaces](https://github.com/nasa/automated_testing_interfaces) | D | **34** | closed | Apache 2.0 | 91 d | 0 | Not specified |
| 42 | [nasa/mimic](https://github.com/nasa/mimic) | D | **33** | silent | Other | 122 d | 0 | C++ |
| 43 | [nasa/camel](https://github.com/nasa/camel) | D | **33** | silent | Other | 122 d | 3 | Python |
| 44 | [nasa/earthdata-conductor](https://github.com/nasa/earthdata-conductor) | D | **28** | silent | none | 91 d | 1 | Not specified |
| 45 | [nasa/sector33](https://github.com/nasa/sector33) | D | **28** | silent | none | 91 d | 2 | HTML |
| 46 | [nasa/spreadsheet-row-indexer](https://github.com/nasa/spreadsheet-row-indexer) | D | **28** | silent | none | 122 d | 0 | Python |
| 47 | [nasa/spaceapps](https://github.com/nasa/spaceapps) | D | **20** | closed | none | 61 d | 1408 | Not specified |

## Active but not recommended

**114** of the 209 active repositories are active without a usable
contribution route — `silent` (tracker open, no guide), `gated` (guide, tracker
closed) or `closed` (neither). Pushing a PR into one of these is not forbidden, it
is simply unplanned for: nothing states what the maintainers expect, and no issue
thread exists to ask. If one of them is a tool you actually depend on, the
productive move is an issue offering to write the `CONTRIBUTING.md`, not an
unannounced pull request. Per-repository detail is in
[`issues/silent/`](issues/silent/README.md).

| Repository | Status | Score | Last push | ★ |
| --- | --- | --- | --- | --- |
| [nasa/hermes](https://github.com/nasa/hermes) | silent | 76 | 4 d | 62 |
| [nasa/SBN](https://github.com/nasa/SBN) | silent | 76 | 5 d | 46 |
| [nasa/fprime-tools](https://github.com/nasa/fprime-tools) | silent | 76 | 6 d | 39 |
| [nasa/EdsLib](https://github.com/nasa/EdsLib) | silent | 76 | 6 d | 42 |
| [nasa/fprime-gds](https://github.com/nasa/fprime-gds) | silent | 76 | 10 d | 50 |
| [nasa/wavepool](https://github.com/nasa/wavepool) | silent | 73 | 4 d | 9 |
| [nasa/fprime-examples](https://github.com/nasa/fprime-examples) | silent | 73 | 6 d | 10 |
| [nasa/opera-sds-pge](https://github.com/nasa/opera-sds-pge) | silent | 73 | 11 d | 18 |
| [nasa/COTS-Star-Tracker](https://github.com/nasa/COTS-Star-Tracker) | silent | 72 | 3 d | 128 |
| [nasa/GMAT](https://github.com/nasa/GMAT) | silent | 72 | 19 d | 159 |
| [nasa/HDTN](https://github.com/nasa/HDTN) | silent | 72 | 26 d | 151 |
| [nasa/ogma](https://github.com/nasa/ogma) | silent | 71 | 7 d | 594 |
| [nasa/python_cmr](https://github.com/nasa/python_cmr) | silent | 68 | 37 d | 29 |
| [nasa/muscat](https://github.com/nasa/muscat) | silent | 68 | 41 d | 35 |
| [nasa/PWOM](https://github.com/nasa/PWOM) | silent | 67 | 6 d | 2 |
| [nasa/opera-sds](https://github.com/nasa/opera-sds) | silent | 65 | 31 d | 15 |
| [nasa/ASTER-Data-Resources](https://github.com/nasa/ASTER-Data-Resources) | silent | 65 | 37 d | 8 |
| [nasa/opera-sds-bach-api](https://github.com/nasa/opera-sds-bach-api) | silent | 65 | 41 d | 6 |
| [nasa/opera-sds-ops](https://github.com/nasa/opera-sds-ops) | silent | 63 | 17 d | 3 |
| [nasa/MODIS-VIIRS-Data-Resources](https://github.com/nasa/MODIS-VIIRS-Data-Resources) | silent | 63 | 23 d | 3 |
| [nasa/GHRC-PyLOT](https://github.com/nasa/GHRC-PyLOT) | silent | 63 | 24 d | 1 |
| [nasa/opera-sds-bach-ui](https://github.com/nasa/opera-sds-bach-ui) | silent | 63 | 30 d | 3 |
| [nasa/scrub](https://github.com/nasa/scrub) | silent | 63 | 61 d | 50 |
| [nasa/opera-sds-pcm](https://github.com/nasa/opera-sds-pcm) | closed | 60 | 1 d | 31 |
| [nasa/GeneLab-Training](https://github.com/nasa/GeneLab-Training) | silent | 60 | 38 d | 53 |

_…and 89 more in `db/contribution_targets.csv`._

## How to use this

1. Take the top three of tier A. Read the issue tracker, not the README — the
   tracker is where the maintainers' current expectations live.
2. Pick an issue that is already open and specific. Do not invent work: on a small
   project the maintainer has usually done the triage, and an issue with a clear
   scope is an invitation.
3. Comment with your intended approach before writing code. On `nasa/ncompare`,
   issue #363 sat open for three months for want of a volunteer.
4. Run the existing test suite on a clean checkout first. If it is red, that is
   information, and often the most useful issue you can file.

## Limits, stated plainly

- The weights are judgement, not regression. They were chosen to encode the
  reasoning in `§7.5.1` of [`../AI_CONTEXT.md`](../AI_CONTEXT.md) and are open to
  revision.
- Reputation, response latency and review tone are invisible here. A tier A row
  can still be a project whose maintainer is on leave.
- Stars are a poor proxy for maintainer capacity; they were used only to keep the
  fit band honest, and that is the weakest component in the model.
- Regenerate with `python tools/rank_contribution_targets.py` after any new scan.
