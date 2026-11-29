# Dataset — NASA repository registry (MS Access)

> Status: generated · Class: `DATA` (GitHub API metadata) + `ORIGINAL` (schema and tooling) · Verified: 2026-11-29

A local MS Access database that consolidates the public repository inventory of the `nasa` GitHub
organisation into one editable table. It exists for management and review rather than publication: the
binary is regenerable from the API and is therefore **not committed** to the repository.

## Why Access

The registry is meant to be filtered, sorted, annotated and corrected by hand — for example to record
which repositories were reviewed for a dossier, or to mark a repository as adopted. Access gives that
without writing an application. The same rows are also exported to CSV, so nothing depends on Access
for reading the data.

## Files

| File | Tracked | Purpose |
| --- | --- | --- |
| `db/nasa_github_repositories.accdb` | No (git-ignored) | The registry itself, table `nasa_github_repositories` |
| `db/nasa_github_repositories.csv` | No (git-ignored) | Flat export, UTF-8 with BOM, one row per repository |
| `tools/export_nasa_repos.py` | Yes | Fetches the organisation and writes the CSV |
| `tools/build_access_db.ps1` | Yes | Creates the `.accdb` and loads the CSV |

Ignoring both generated files follows the data rule in [`08-DATASETS-AND-APIS/README.md`](../README.md)
§D4: commit schemas, fixtures and retrieval scripts — never bulk data.

## Contribution contract columns

The last eight columns answer a different question from the rest of the row: not *what* the repository is, but
*whether an outsider can act on it*. They are filled by a separate scan, because probing 636 repositories
through the API would exhaust the anonymous rate limit.

```bash
python tools/export_nasa_repos.py --org nasa --out db/nasa_github_repositories.csv
python tools/scan_contributions.py          # 3,180 HEAD + 526 README fetches, ~2 min, cached
pwsh -NoProfile -File tools/build_access_db.ps1   # reads the enriched CSV
```

Status derivation, where *guide* means `CONTRIBUTING.md` or imperative guidance in the `README`: `open` = guide + code of conduct + issues · `documented` = guide + issues ·
`silent` = issues but no guide anywhere · `gated` = guide without issues · `closed` = neither.

Result on 2026-11-29: open 14 · documented 135 · silent 471 · gated 3 · closed 13. Guide found in `CONTRIBUTING.md` 110, `README.md` 42, none 484 — the README pass recovered 42 repositories the first version had mislabelled `silent`. The shortlist and the
reasoning are in [`docs/contributions.md`](../../docs/contributions.md).

## Rebuild

```bash
python tools/export_nasa_repos.py --org nasa --out db/nasa_github_repositories.csv
pwsh -NoProfile -File tools/build_access_db.ps1
```

Requires Python 3.11+ with no third-party packages, and Microsoft Access 2007 or later. The first
command makes seven unauthenticated GitHub API calls; with `--token` a personal access token raises the
rate limit.

## Table `nasa_github_repositories`

| Field | Type | Rules | Meaning |
| --- | --- | --- | --- |
| `repo_id` | AutoNumber | Primary key | Surrogate key |
| `full_name` | Short Text (200) | Required, unique | `owner/repo` |
| `repo_name` | Short Text (100) | Required | Repository name |
| `owner` | Short Text (100) | Required, indexed | Organisation or user |
| `language` | Short Text (50) | Required, indexed | Primary language, or `Not specified` |
| `license` | Short Text (120) | Required | License label, or `Not specified` |
| `age_value` | Long Integer | Required, `>0`, indexed with `age_unit` | Magnitude of the last update |
| `age_unit` | Short Text (10) | Required, `In ('minutes','hours','days','weeks','months','years')` | Unit that qualifies `age_value` |
| `is_public` | Yes/No | Required | Publicly readable |
| `url` | Short Text (255) | Required | Canonical repository URL |
| `description` | Long Text | Optional | Repository description, may be empty |
| `last_pushed` | Date/Time | Optional | Absolute timestamp the age was derived from |
| `captured_on` | Date/Time | Optional | When the snapshot was taken |
| `has_contributing` | Yes/No | — | `CONTRIBUTING.md` published |
| `has_code_of_conduct` | Yes/No | — | `CODE_OF_CONDUCT.md` published |
| `has_governance` | Yes/No | — | `GOVERNANCE.md` published |
| `guide_source` | Short Text (20) | `In ('CONTRIBUTING.md','README.md','none')` | Where the contribution guide was found |
| `issues_enabled` | Yes/No | — | GitHub issue tracker open |
| `contribution_score` | Long Integer | `>=0 AND <=4` | Guide + code of conduct + governance + issues |
| `contribution_status` | Short Text (20) | `In ('open','documented','silent','gated','closed','unscanned')` | What an outsider can actually do |
| `contribution_checked` | Date/Time | — | When the contract was probed |

### Why the age is two columns

`"2 hours ago"` in a single text column cannot be sorted, filtered or compared. Splitting it gives a
numeric field for logic (`WHERE age_value <= 24 AND age_unit = 'hours'`) and a text field that states the
unit. `last_pushed` keeps the absolute time so the age can be recomputed — the two age columns are a
snapshot and go stale, the timestamp does not.

## Snapshot contents — 2026-11-29

| Metric | Value |
| --- | --- |
| Rows | 636 (matches the 636 repositories reported by the organisation page) |
| Public / private | 636 / 0 — the export requests `type=public` only |
| Distinct languages | 44 |
| Distinct licenses | 9 |
| `language = 'Not specified'` | 108 |
| `license = 'Not specified'` | 261 |
| Age distribution | years 316 · days 163 · months 144 · hours 13 |

## Known limitations

- **It is a snapshot.** Ages are frozen at capture time; re-run the export to refresh. Do not treat
  `age_value` as live.
- **`license` is GitHub's label, not an SPDX identifier.** `Other` means GitHub could not classify the
  file; `Not specified` means no license file was detected. Both require opening the repository's
  `LICENSE` before any reuse — see the S6 dossier, section 4.
- **Descriptions are raw GitHub text**, sometimes truncated by the API and sometimes absent.
- **No stars, forks or open issues.** Deliberately out of scope; add columns if they earn their place.
- **Access is proprietary.** The CSV is the portable artefact; nothing here requires Access to read.

## Suggested next steps

1. Add a `Reviewed` (Yes/No) and `Notes` field so the table doubles as a review log for the source
   dossiers.
2. Build a query for stale candidates:
   `SELECT RepoName, LastPushed FROM Repositories WHERE LastPushed < DateAdd('yyyy', -1, Now()) ORDER BY LastPushed;`
3. Attach a combo box to `age_unit` using the validation list already stored in the field description.

## Viewer

The registry is queryable in a browser through [Project 05](../../09-ENGINEERING-PROJECTS/05-nasa-repository-registry/):
a Spring Boot API reads the `.accdb` through UCanAccess and a React client renders search, filters, sorting
and pagination. Start the backend on `:8080` and the Vite dev server on `:5173`.
## Sources

GitHub REST API, `GET /orgs/nasa/repos?type=public` — classified `DATA` under register entry
[S6](../../SOURCES.md), verified 2026-11-29. Organization page: <https://github.com/nasa>.
