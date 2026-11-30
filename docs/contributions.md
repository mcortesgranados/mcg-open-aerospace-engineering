# Contribution Ledger

> Status: active · Class: `ORIGINAL` · Verified: 2026-11-29

A record of work directed at external repositories, and of the ones where such work is actually welcome.

It exists because **recognition upstream is not something you can schedule**. A merged commit depends on a
maintainer's capacity; a documented, dated, citable contribution does not. This page is the part under our
control, and it is the artefact that makes outside work visible when nobody upstream will list it.

---

## 1. What gets recorded

| Field | Meaning | Example |
| --- | --- | --- |
| `upstream` | Repository targeted | `nasa/fprime` |
| `base_commit` | Commit the work was based on | `9f2c1ab` |
| `kind` | `docs`, `test`, `bugfix`, `feature`, `data`, `review` | `bugfix` |
| `artefact` | Where the work lives | PR URL, fork URL, DOI |
| `status` | `merged`, `open`, `closed-unmerged`, `fork-only`, `reported` | `fork-only` |
| `date` | Date of the last state change | 2026-11-29 |
| `evidence` | What proves it | commit hash, SWHID, DOI |

**Status vocabulary.** `merged` is the only state that implies maintainer endorsement. `fork-only` must
never be described as accepted, and `closed-unmerged` should record the stated reason, if any was given.

## 2. Log

No entries yet. The first row will appear here when a change is proposed or published upstream.

| Upstream | Kind | Artefact | Status | Date |
| --- | --- | --- | --- | --- |
| _none yet_ | — | — | — | — |

---

## 3. Which repositories accept outside work

`tools/scan_contributions.py` probes every repository for a contribution contract:

```bash
python tools/scan_contributions.py                  # full scan, cached in db/contribution_cache.json
python tools/scan_contributions.py --limit 50       # partial run, most-starred first
python tools/scan_contributions.py --refresh-days 0 # ignore the cache
```

It reads `CONTRIBUTING.md`, `CODE_OF_CONDUCT.md` and `GOVERNANCE.md` from `raw.githubusercontent.com` (no API
quota, no token) and combines them with the `has_issues` flag from the API listing.

| Status | Contract | Meaning for an outsider |
| --- | --- | --- |
| `open` | contributing + code of conduct + issues | There is a stated process and a channel. Act. |
| `documented` | contributing + issues | Guidance without a conduct policy; still workable. |
| `silent` | issues only, no guide anywhere | A channel but no rules — expect a maintainer to improvise. |
| `gated` | contributing, issues disabled | Documentation for an internal team; no entry point. |
| `closed` | neither | Published for transparency, not for co-development. |

### Scan result, 2026-11-29 — all 636 repositories

| Status | Count | Guide found in |
| --- | --- | --- |
| `open` | **14** | 12 × `CONTRIBUTING.md`, 2 × `README.md` |
| `documented` | **135** | 98 × `CONTRIBUTING.md`, 37 × `README.md` |
| `silent` | **471** | none anywhere |
| `gated` | 3 | `CONTRIBUTING.md`, tracker closed |
| `closed` | 13 | none, tracker closed |

Where the guide lives, across all 636: `CONTRIBUTING.md` **110**, `README.md` **42**, nowhere **484**.

The shape of the organisation is still the finding: **471 of 636** repositories run an issue tracker and publish
no contribution guide anywhere.

### Why the first scan was wrong

The first version probed only the conventional files and reported **513 silent / 95 documented**. A sample of
40 `silent` repositories showed 15 % do document contributions in the README — `nasa/astrobee` ("we welcome
contributions from the public"), `nasa/XPlaneConnect`, `nasa/apod-api` ("we do accept pull requests"), plus
`nasa/stitchee`, `nasa/MXMCPy` and `nasa/CryptoLib` at lower star counts.

The scanner now reads `README.md` when `CONTRIBUTING.md` is absent and records the location in `GuideSource`.
The phrase list had to be tightened: matching the bare stem `contribut` produced three false positives on
"Contributors" thank-you tables out of six sampled hits. It now requires a heading that names the act
(`Contributing`, not `Contributors`) or an imperative phrase ("contributions are welcome", "submit a pull
request").

Result: **42 repositories moved out of `silent`**, `open` went 12 → 14, `documented` 95 → 135.

### The 14 repositories open to outside contributions

| Repository | Language | Stars | Score | Guide |
| --- | --- | --- | --- | --- |
| [nasa/fprime](https://github.com/nasa/fprime) | C++ | 11,905 | 4/4 | `CONTRIBUTING.md` |
| [nasa/cFS](https://github.com/nasa/cFS) | C | 1,597 | 3/4 | `CONTRIBUTING.md` |
| [nasa/EMIT-Data-Resources](https://github.com/nasa/EMIT-Data-Resources) | HTML | 201 | 3/4 | `CONTRIBUTING.md` |
| [nasa/GEDI-Data-Resources](https://github.com/nasa/GEDI-Data-Resources) | Jupyter Notebook | 110 | 3/4 | `CONTRIBUTING.md` |
| [nasa/LPDAAC-Data-Resources](https://github.com/nasa/LPDAAC-Data-Resources) | Jupyter Notebook | 81 | 3/4 | `CONTRIBUTING.md` |
| [nasa/VITALS](https://github.com/nasa/VITALS) | Jupyter Notebook | 61 | 3/4 | `CONTRIBUTING.md` |
| [nasa/ECOSTRESS-Data-Resources](https://github.com/nasa/ECOSTRESS-Data-Resources) | Jupyter Notebook | 49 | 3/4 | `CONTRIBUTING.md` |
| [nasa/AppEEARS-Data-Resources](https://github.com/nasa/AppEEARS-Data-Resources) | Jupyter Notebook | 38 | 3/4 | `CONTRIBUTING.md` |
| [nasa/ncompare](https://github.com/nasa/ncompare) | Python | 34 | 3/4 | `CONTRIBUTING.md` |
| [nasa/eo-metadata-tools](https://github.com/nasa/eo-metadata-tools) | Python | 27 | 3/4 | `CONTRIBUTING.md` |
| [nasa/oceandata-notebooks](https://github.com/nasa/oceandata-notebooks) | Jupyter Notebook | 24 | 3/4 | `CONTRIBUTING.md` |
| [nasa/open-science-tools](https://github.com/nasa/open-science-tools) | Jupyter Notebook | 15 | 3/4 | `README.md` |
| [nasa/smd-open-science-guidelines](https://github.com/nasa/smd-open-science-guidelines) | Makefile | 7 | 3/4 | `README.md` |
| [nasa/LSDAO](https://github.com/nasa/LSDAO) | Makefile | 1 | 3/4 | `CONTRIBUTING.md` |

`fprime` is the only repository scoring 4/4 — contribution guide, code of conduct, governance and an open
tracker. Its own guide sets the expectation: *"opening an issue is an approval gate; do not invest
significant implementation effort until maintainers confirm that the work is in scope."*

### Named counterexamples

| Repository | Status | Why |
| --- | --- | --- |
| `nasa/opera-sds-pcm` | `closed` | Issues disabled, no contributing guide, no code of conduct, no `CODEOWNERS`, no contact address |
| `nasa/openmct` | `documented` | `CONTRIBUTING.md` present, issues open, no code of conduct published |
| `nasa/ogma` | `silent` | Issues open, no contribution policy of any kind |

---

## 3b. Per-repository screening

Every `silent` repository has its own dossier under [`docs/issues/silent/`](issues/silent/README.md) — 471
files, one per repository, each stating why it is silent, what is particular about it, whether an issue is
worth filing, and a paste-ready draft when it is.

| Bucket | Repositories | Recommendation |
| --- | --- | --- |
| `no-license-active` | 53 | File the **license** issue first — without one, reuse and contributions are both blocked |
| `licensed-active` | 79 | Offer a `CONTRIBUTING.md` as a PR |
| `no-license-dormant` | 30 | Only if you intend to use the code |
| `licensed-dormant` | 32 | Low priority |
| `abandoned` | 277 | **Do not file** — nothing pushed in over two years |

Only 132 are worth an issue at all, and of those perhaps a dozen are worth *your* time. The rest are
screening results, not a to-do list.

---

## 3c. Where a contribution is actually likely to land

The scan above answers *who publishes a contribution process*. It does not answer the question a
contributor actually asks: **where will my pull request be reviewed?**

[`contribution-targets.md`](contribution-targets.md) (or the same text [rendered as HTML](contribution-targets.html)) answers that for the 209 repositories with a push in
the last four months — ranked from most to least likely, with the reasons stated. It runs in two passes:

| Pass | Input | Coverage | What it can see |
| --- | --- | --- | --- |
| **Prior** | the captured dataset | all 209 | process, licence, recency, project size, tracker flag |
| **Measured** | the GitHub API, read per repository | 15 | open issues, open PRs, merges in 90 days, distinct authors, dispatch |

The measured pass exists because the prior is confidently wrong in both directions. It ranked
`nasa/LPDAAC-Data-Resources` first at a score of 100 — guide, conduct, open tracker, pushed two days
earlier — against a tracker with **zero issues** and one merge per quarter. It ranked
`nasa/terra-ui-components` sixteenth, and that repository merges **42 pull requests in 90 days**. Those two
corrections are the argument for reading the page instead of trusting the table.

Two numbers from that pass are worth carrying in your head:

- **Dispatch** = `merged / (merged + open)`. `nasa/openmct` sits at **0.14** with 60 open PRs against 10
  merges and 13,234 stars: attention is not capacity. `nasa/fpp` sits at **0.94**.
- **An empty tracker is not an open door.** It is an absent conversation. `nasa/LPDAAC-Data-Resources` and
  `nasa/VITALS` both publish complete contribution guides over an issue list with nothing in it, and both
  merge about one pull request per quarter from a single account.

## 4. Rules for using this ledger

1. **Never call a fork "accepted".** Endorsement requires a merged commit; anything else is `fork-only`.
2. **Cite the base commit.** A fork that does not name the upstream commit it diverged from is not traceable.
3. **Mint a DOI when publishing.** Zenodo or Software Heritage turns a fork into a citable artefact with a
   permanent identifier.
4. **Record the refusal.** A `closed-unmerged` entry with its stated reason is more useful than silence — it
   tells the next person not to repeat the attempt.
5. **Do not invest before the gate.** In repositories that gate contributions through issues, confirm scope first.

## Sources

GitHub REST API (`/orgs/nasa/repos`, 2026-11-29) plus `raw.githubusercontent.com` probes: 3,180 HEAD requests
for the contract files and 526 README fetches for the fallback, over 636 repositories. Raw probe results: `db/contribution_cache.json`. Ranked output:
`db/nasa_github_repositories_enriched.csv`. Register entry: [`SOURCES.md`](../SOURCES.md) S6.
