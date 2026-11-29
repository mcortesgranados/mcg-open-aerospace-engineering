# 01 — SpaceX

> Status: scaffold · Class: `OFFICIAL` (sources) + `ORIGINAL` (analysis) · Verified: 2026-11-28

Public-documentation-based engineering analysis of SpaceX vehicles, the Starlink constellation and mission operations.

**This directory is not affiliated with SpaceX.** It summarizes publicly released material and adds original, clearly labeled engineering analysis. No proprietary data, no reverse-engineered specifications.

## Subdirectories

| Directory | Scope | Primary sources |
| --- | --- | --- |
| [`falcon-9/`](falcon-9/) | Two-stage reusable launch vehicle: architecture, staging, recovery, payload accommodations, environments | [Falcon Payload User's Guide](../SOURCES.md#s4--falcon-payload-users-guide); [spacex.com](https://www.spacex.com/) |
| [`falcon-heavy/`](falcon-heavy/) | Tri-core heavy-lift configuration: structural coupling, performance envelope, mission classes | Falcon Payload User's Guide; official mission pages |
| [`starship/`](starship/) | Super Heavy + Ship: full-reuse architecture, propulsion, program milestones as publicly reported | Official program pages and published statements only |
| [`dragon/`](dragon/) | Cargo and Crew Dragon: systems, docking, life support, recovery | Official mission pages |
| [`starlink/`](starlink/) | Constellation design, orbital shells, user terminals, inter-satellite links | [starlink.com](https://www.starlink.com/); public orbital data (CelesTrak) |
| [`missions-and-operations/`](missions-and-operations/) | Launch campaigns, recovery operations, rideshare integration, range and regulatory context | [Rideshare Payload User's Guide](../SOURCES.md#s5--rideshare-payload-users-guide) |

## What belongs here

- Descriptions of vehicle architecture grounded in an official document.
- Engineering interpretation of published interfaces (fairing envelope, payload environment, integration flow).
- Mission timelines and operational patterns reconstructed from public information.
- Constellation geometry analysis based on public orbital element sets (class `DATA`).

## What does not belong here

- Performance figures without a cited official source.
- Speculation about internal design, costs or unpublished capabilities.
- Copied pages, images or PDFs from vendor sites.
- Any claim that this repository speaks for SpaceX.

## Writing rules for this directory

1. Every vehicle statement cites either the current Falcon Payload User's Guide or an official page, with an access date.
2. Distinguish "documented by SpaceX" from "analysis by this project" using the markers in [`AI_CONTEXT.md`](../AI_CONTEXT.md#0-how-to-use-this-document).
3. Performance numbers are quoted, never derived or extrapolated; if a derived value is useful, label it `[ORIGINAL] derived` and show the assumption.
4. Include the disclaimer block on every dossier page:

```markdown
> Independent analysis. Not affiliated with SpaceX. Vehicles are described from publicly
> released documentation; simplified models are not flight-representative.
```

## Sources

- SpaceX official site — <https://www.spacex.com/> (`OFFICIAL`, verified 2026-11-28)
- Starlink — <https://www.starlink.com/> (`OFFICIAL`, verified 2026-11-28)
- Falcon Payload User's Guide — <https://content.spacex.com/cms-assets/assets/falcon-users-guide-2025-05-09.pdf> (`DOCS`, verified 2026-11-28)
- Rideshare Payload User's Guide — <https://storage.googleapis.com/rideshare-static/Rideshare_Payload_Users_Guide.pdf> (`DOCS`, verified 2026-11-28)
- Full records: [`SOURCES.md`](../SOURCES.md) §2 (S1, S2, S4, S5)

> Note: `github.com/SpaceX` is **not** a SpaceX source — see [`SOURCES.md`](../SOURCES.md#s3--githubcomspacex-reclassified-not-an-official-source).
