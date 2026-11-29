# 11 — References

> Status: scaffold · Class: `DOCS` · Verified: 2026-11-28

A curated reference library: **indexes and metadata**, not a repository of copied documents. Full source records, licenses and verification dates live in [`SOURCES.md`](../SOURCES.md).

## Subdirectories

| Directory | Scope | Typical entries |
| --- | --- | --- |
| [`spacex/`](spacex/) | SpaceX primary documents | Falcon Payload User's Guide, Rideshare Payload User's Guide, official pages |
| [`nasa/`](nasa/) | NASA/NTRS/software catalog references | Report indexes by discipline, catalog entries, API docs |
| [`esa-and-international/`](esa-and-international/) | ESA, JAXA, ISRO, CNSA and other agencies | Mission documentation, open data portals |
| [`standards-and-handbooks/`](standards-and-handbooks/) | CCSDS, NASA/SP series, ECSS, ISO where publicly available | Standards index with scope notes |
| [`bibliography/`](bibliography/) | Books and papers that cannot be redistributed | Citation records with edition/DOI |

## Entry template

```markdown
## <Document title>

| Field | Value |
| --- | --- |
| Author / organization |  |
| Document ID / edition |  |
| Year |  |
| Class | DOCS |
| URL |  |
| Redistribution | not permitted / permitted (basis) |
| Relevance |  |
| Used by | <pages/projects> |
| Verified | YYYY-MM-DD |
```

## Hard rules

1. **No mirrored files.** Vendor guides, standards and papers are linked, never stored, unless the license explicitly permits redistribution.
2. **One canonical record.** Metadata lives in `SOURCES.md`; this directory holds the topical index and usage notes. Do not duplicate license fields — link to the source record.
3. **Edition awareness.** User guides are versioned documents; always record the edition (e.g., Falcon guide edition dated 2025-05-09) and check for a newer filename before citing.
4. **Superseded documents** are marked `Status: superseded` with a pointer to the current edition, never deleted.

## Current primary references

| Document | Edition / date | Record |
| --- | --- | --- |
| Falcon Payload User's Guide | 2025-05-09 | [`SOURCES.md` S4](../SOURCES.md#s4--falcon-payload-users-guide) |
| Rideshare Payload User's Guide | current (undated edition) | [`SOURCES.md` S5](../SOURCES.md#s5--rideshare-payload-users-guide) |
| CelesTrak Usage Policy | authored 2026-05-15, updated 2026-11-16 | [`SOURCES.md` S10](../SOURCES.md#s10--celestrak) |
| NASA Software Catalog | 2025–26 edition | [`SOURCES.md` S7](../SOURCES.md#s7--nasa-software-catalog) |

## What does not belong here

- Links that were never verified.
- Aggregator or mirror sites hosting vendor PDFs.
- News articles about launches (no durable engineering content).
- Duplicated license metadata (link to `SOURCES.md`).
