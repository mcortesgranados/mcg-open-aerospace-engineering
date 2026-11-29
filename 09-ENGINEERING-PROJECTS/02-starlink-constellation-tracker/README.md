# Project 02 — Starlink Constellation Tracker

> Status: specified (not implemented) · Class: `ORIGINAL` · Phase: 4 · Verified: 2026-11-28
>
> **Independent educational project. Not affiliated with SpaceX or Starlink. Orbital data is public; propagation is approximate.**

A satellite visualization and orbital tracking application: acquire public orbital element sets, propagate positions, render the constellation, and answer engineering questions about shell geometry, coverage and passes.

---

## 1. Purpose

Make orbital mechanics tangible: convert public element sets into positions, render them on a globe, and quantify constellation behavior (altitude/inclination distribution, plane structure, visibility windows) with honest numerical tolerances.

## 2. Architecture

```mermaid
flowchart LR
  CT[CelesTrak GP/SupGP<br/>CSV, cached] --> ING[Ingest + freshness check]
  ING --> NORM[Normalizer<br/>elements + epoch + source]
  NORM --> PROP[Propagation service<br/>SGP4]
  PROP --> API[FastAPI<br/>states · tracks · passes · analytics]
  API --> WEB[React + Three.js globe]
  PROP --> CACHE[(Optional TimescaleDB cache)]
```

Key separation: **ingest** never propagates; **propagation** never renders; **web** never fetches CelesTrak directly.

## 3. Technologies

| Layer | Choice | Note |
| --- | --- | --- |
| Language | Python 3.11+ | Numeric ecosystem |
| API | FastAPI + Pydantic | Typed contracts, generated docs |
| Propagation | SGP4 implementation via a maintained library (e.g., `sgp4` bindings) | Version pinned; validated against reference vectors |
| Numerics | NumPy | Vectorized propagation over thousands of objects |
| Rendering | Three.js (adopted), CesiumJS (candidate for globe-accurate views) | MIT / Apache-2.0 |
| Frontend | React + TypeScript | Time control, object inspection |
| Optional storage | TimescaleDB | Cached propagated states for replay |

## 4. Data sources

| Source | Class | Terms |
| --- | --- | --- |
| CelesTrak GP / SupGP element sets | `DATA` | CelesTrak Usage Policy — CSV preferred, gzip, one download per 2 h cycle, stop on non-200 |
| CelesTrak SATCAT | `DATA` | Object metadata; same policy |
| Starlink service pages | `OFFICIAL` | Context only; not orbital data |

**Format constraint:** 5-digit catalog numbers were exhausted on 2026-07-11; objects numbered 100000+ are unavailable in TLE. The tracker uses CelesTrak CSV/JSON GP and keeps an internal element/state model.

## 5. Functional requirements

| ID | Requirement | Acceptance |
| --- | --- | --- |
| FR-1 | Configurable constellation selection (GROUP or NAME query) | Selection reproducible from a config file |
| FR-2 | Propagation with explicit frame (TEME) and time-scale handling | Matches reference state vectors within stated tolerance |
| FR-3 | Freshness indicator per object (element-set epoch age) | Visible in API and UI; stale objects flagged |
| FR-4 | 3D globe with orbit tracks and ground tracks | ≥5,000 objects at ≥30 FPS |
| FR-5 | Observer pass prediction (rise / culmination / set) with elevation mask | Validated against an independent implementation |
| FR-6 | Shell analytics: altitude, inclination, RAAN distribution | Exported as CSV + chart |
| FR-7 | Time scrubbing with cached propagation | No recomputation stutter at 1×–60× speed |
| FR-8 | Offline mode using recorded fixtures | Full test suite passes without network |

## 6. Directory structure

```text
02-starlink-constellation-tracker/
├── README.md
├── pyproject.toml
├── .env.example
├── ingest/
│   ├── celestrak_client.py    # policy-compliant fetch + cache
│   ├── normalize.py           # → internal element model
│   └── freshness.py           # epoch age tracking
├── propagation/
│   ├── sgp4_wrapper.py
│   ├── frames.py              # TEME → ECEF → geodetic
│   └── timescales.py
├── api/
│   ├── main.py
│   └── models.py
├── analytics/
│   ├── shells.py
│   └── passes.py
├── web/
│   └── src/                   # React + Three.js scene
├── tests/
│   ├── fixtures/              # recorded GP snapshots (small)
│   └── test_propagation.py
└── docs/
    ├── conventions.md         # frames, time scales, units
    ├── data-policy.md         # CelesTrak compliance
    └── accuracy.md            # tolerances and validation
```

## 7. Roadmap

| Milestone | Deliverable | Exit criteria |
| --- | --- | --- |
| M1 | Ingest + normalization + freshness | Policy-compliant fetch; fixtures recorded; freshness surfaced |
| M2 | Propagation + validation | Reference-vector tests pass; tolerance documented |
| M3 | API | Contract tests; OpenAPI published |
| M4 | 2D ground-track view | Tracks render correctly for a known date |
| M5 | 3D globe | 5,000 objects at ≥30 FPS |
| M6 | Pass prediction + shell analytics | Validated passes; analytics export |
| M7 | Hardening | Offline mode complete; caching strategy documented |

## 8. Testing strategy

| Level | Scope | Method |
| --- | --- | --- |
| Propagation correctness | State vectors vs. published test vectors | Tolerance-based assertions |
| Cross-implementation | Compare against an independent propagator (e.g., Orekit) | Statistical agreement report |
| Frame/time conversion | TEME→ECEF→geodetic round-trip | Property-based tests |
| Ingest | Policy compliance (format, caching, non-200 handling) | Mocked HTTP + recorded fixtures |
| API | Schema and behavior | Contract tests |
| Frontend | Rendering smoke + performance | Playwright + frame-time profiling |

Never call CelesTrak in CI.

## 9. Documentation requirements

- Conventions document: frames, time scales, units, element-set semantics.
- Data policy note: what the client does and does not do (and why).
- Accuracy statement: propagator, input data quality, expected error growth.
- API reference with example requests and responses.
- Performance notes: object count vs. frame rate, caching strategy.
- Spanish README (`README.es.md`).
