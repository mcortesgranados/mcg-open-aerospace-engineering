# 02 — NASA

> Status: scaffold · Class: `OFFICIAL` + `DOCS` + `DATA` · Verified: 2026-11-28

NASA programs, open software, public APIs and technical report archives, organized for engineering reuse rather than news consumption.

## Subdirectories

| Directory | Scope | Access path |
| --- | --- | --- |
| [`programs-and-missions/`](programs-and-missions/) | Artemis, SLS, Orion, Mars exploration, Earth observation, deep-space science | Mission pages, NTRS |
| [`software-catalog/`](software-catalog/) | Codes from `software.nasa.gov`: purpose, release type, access route, license status | Software Catalog |
| [`data-and-apis/`](data-and-apis/) | `api.nasa.gov`, Earthdata GIBS, imagery, space-weather data consumption patterns | API portal |
| [`technical-reports/`](technical-reports/) | Report indexes and summaries organized by discipline | NTRS |

## Access rules that matter

| Source | Rule |
| --- | --- |
| Software Catalog | Software is available at no charge but **not uniformly open source**. Record the release type: General Public Release, Open Source Release, U.S. Release Only, U.S. and Foreign Release, U.S. Government Purpose Release. Only "Open Source Release" may be classed `OSS`. |
| GitHub organization | 636 public repositories, licenses **vary per repository**. Open the `LICENSE` file before reuse; do not assume a NASA-wide license. |
| `api.nasa.gov` | Developer key required for sustained use. Verified limits: 1,000 requests/hour per key; `DEMO_KEY` limited to 30/hour and 50/day per IP. |
| NTRS | Public reading; redistribution rights vary per document. Cite document IDs, do not mirror PDFs. |

### Endpoint stability watch (verified 2026-11-28)

| Endpoint | Status |
| --- | --- |
| APOD | Migrated to a WordPress endpoint on 2026-09-10; legacy API archived 2026-12-01 |
| Earth | Archived; replaced by Earthdata GIBS |
| Mars Rover Photos | Archived |

Consumers must not hard-code legacy URLs. Add an adapter plus a deprecation watch entry when integrating ([`08-DATASETS-AND-APIS/apis/`](../08-DATASETS-AND-APIS/apis/)).

## What belongs here

- Structured summaries of NASA programs relevant to engineering study.
- Catalog entries with release type and access procedure.
- API integration notes with verified limits and sample requests.
- Discipline-organized indexes of NTRS reports.

## What does not belong here

- News summaries without engineering content.
- Mirrored PDFs or imagery without a permissive license.
- Claims that any NASA code is "open source" without a release-type check.

## Sources

- NASA GitHub — <https://github.com/nasa> (`OSS`, verified 2026-11-28)
- NASA Software Catalog — <https://software.nasa.gov/> (`OFFICIAL`, verified 2026-11-28)
- NTRS — <https://ntrs.nasa.gov/> (`DOCS`, verified 2026-11-28)
- NASA APIs — <https://api.nasa.gov/> (`DATA`, verified 2026-11-28)
- Full records: [`SOURCES.md`](../SOURCES.md) §2 (S6–S9)
