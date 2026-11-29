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
| `silent` | issues only | A channel but no rules — expect a maintainer to improvise. |
| `gated` | contributing, issues disabled | Documentation for an internal team; no entry point. |
| `closed` | neither | Published for transparency, not for co-development. |

### Scan result, 2026-11-29 — all 636 repositories

| Status | Count |
| --- | --- |
| `open` | **12** |
| `documented` | 95 |
| `silent` | **513** |
| `gated` | 3 |
| `closed` | 13 |

The shape of the organisation is the finding: **513 of 636** repositories have an issue tracker but no
contribution guide. The channel exists; the process does not.

### The 12 repositories open to outside contributions

| Repository | Language | Stars | Score |
| --- | --- | --- | --- |
| [nasa/fprime](https://github.com/nasa/fprime) | C++ | 11,905 | 4/4 |
| [nasa/cFS](https://github.com/nasa/cFS) | C | 1,597 | 3/4 |
| [nasa/EMIT-Data-Resources](https://github.com/nasa/EMIT-Data-Resources) | HTML | 201 | 3/4 |
| [nasa/GEDI-Data-Resources](https://github.com/nasa/GEDI-Data-Resources) | Jupyter Notebook | 110 | 3/4 |
| [nasa/LPDAAC-Data-Resources](https://github.com/nasa/LPDAAC-Data-Resources) | Jupyter Notebook | 81 | 3/4 |
| [nasa/VITALS](https://github.com/nasa/VITALS) | Jupyter Notebook | 61 | 3/4 |
| [nasa/ECOSTRESS-Data-Resources](https://github.com/nasa/ECOSTRESS-Data-Resources) | Jupyter Notebook | 49 | 3/4 |
| [nasa/AppEEARS-Data-Resources](https://github.com/nasa/AppEEARS-Data-Resources) | Jupyter Notebook | 38 | 3/4 |
| [nasa/ncompare](https://github.com/nasa/ncompare) | Python | 34 | 3/4 |
| [nasa/eo-metadata-tools](https://github.com/nasa/eo-metadata-tools) | Python | 27 | 3/4 |
| [nasa/oceandata-notebooks](https://github.com/nasa/oceandata-notebooks) | Jupyter Notebook | 24 | 3/4 |
| [nasa/LSDAO](https://github.com/nasa/LSDAO) | Makefile | 1 | 3/4 |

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

## 4. Rules for using this ledger

1. **Never call a fork "accepted".** Endorsement requires a merged commit; anything else is `fork-only`.
2. **Cite the base commit.** A fork that does not name the upstream commit it diverged from is not traceable.
3. **Mint a DOI when publishing.** Zenodo or Software Heritage turns a fork into a citable artefact with a
   permanent identifier.
4. **Record the refusal.** A `closed-unmerged` entry with its stated reason is more useful than silence — it
   tells the next person not to repeat the attempt.
5. **Do not invest before the gate.** In repositories that gate contributions through issues, confirm scope first.

## Sources

GitHub REST API (`/orgs/nasa/repos`, 2026-11-29) plus `raw.githubusercontent.com` file probes, 3,180 HEAD
requests over 636 repositories. Raw probe results: `db/contribution_cache.json`. Ranked output:
`db/nasa_github_repositories_enriched.csv`. Register entry: [`SOURCES.md`](../SOURCES.md) S6.
