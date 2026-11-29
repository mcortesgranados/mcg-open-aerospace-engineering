# 08 — Datasets and APIs

> Status: scaffold · Class: `DATA` · Verified: 2026-11-28

The registry that makes the repository auditable: where data comes from, how often it changes, what may be done with it, and how it is moved.

## Subdirectories

| Directory | Scope |
| --- | --- |
| [`datasets/`](datasets/) | One record per dataset: provider, class, cadence, schema, retention, attribution |
| [`apis/`](apis/) | One record per API: base URL, auth, quotas, endpoints in use, deprecation watch |
| [`data-engineering/`](data-engineering/) | Schemas (single source of truth), ingestion pipelines, storage layout, quality gates |
| [`licensing-and-provenance/`](licensing-and-provenance/) | License matrix, attribution text, redistribution decisions, provenance rules |

## Dataset record template

```markdown
## <provider> — <dataset>

| Field | Value |
| --- | --- |
| Provider |  |
| Class | DATA |
| URL |  |
| Format(s) | CSV / JSON / TLE (legacy) |
| Update cadence |  |
| Auth | none / key / agreement |
| Usage policy | <link> |
| Attribution required | yes / no — <text> |
| Redistribution | allowed / not allowed — basis |
| Schema version |  |
| Ingested by | <pipeline / project> |
| Verified | YYYY-MM-DD |
```

## API record template

```markdown
## <API name>

| Field | Value |
| --- | --- |
| Base URL |  |
| Auth |  |
| Rate limit |  |
| Endpoints used |  |
| Response stability |  |
| Deprecation watch |  |
| Client implementation |  |
| Verified | YYYY-MM-DD |
```

## Non-negotiable data rules

| # | Rule |
| --- | --- |
| D1 | Every record carries provenance: source id, class, retrieval time, HTTP status. |
| D2 | Raw snapshots are immutable and content-addressed; transformations are reproducible from them. |
| D3 | Rate limits and update cadences are respected by design, not by hope (CelesTrak: one GP download per 2 h cycle, CSV preferred, stop on non-200). |
| D4 | Never commit large or restricted datasets; commit schemas, fixtures and retrieval scripts. |
| D5 | Simulated values never enter `DATA`-class tables. |
| D6 | Seismic changes to a schema require a version bump and a consumer impact list. |
| D7 | Attribution text lives with the data record, not in a separate wiki page. |

## Known provider constraints (verified)

| Provider | Constraint |
| --- | --- |
| CelesTrak | 5-digit catalog numbers exhausted 2026-07-11; 6-digit objects unavailable in TLE → use CSV/JSON GP. GP updates every 2 h; EOP daily; space weather every 3 h; `jsonDir` at most hourly; stop on any non-200. |
| NASA API | 1,000 req/hour per key; `DEMO_KEY` 30/hour and 50/day per IP. APOD migrates/archives (2026-09-10 → 2026-12-01); Earth and Mars Rover APIs archived. |
| SpaceX-API (community) | Apache-2.0; community-maintained; last push 2024-08-17 at verification. Cache responses; do not present as official. |

## Sources

Detailed provider records: [`SOURCES.md`](../SOURCES.md) §2 (S9, S10, S11). Schema contracts: [`ARCHITECTURE.md`](../ARCHITECTURE.md) §4.
