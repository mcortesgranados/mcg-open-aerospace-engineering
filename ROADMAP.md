# ROADMAP.md — Development Phases, Milestones and Exit Criteria

> Owns: phase plan, milestones, dependencies, deliverables, exit criteria.
> Does not own: technology rationale ([`AI_CONTEXT.md`](AI_CONTEXT.md) §5), source records ([`SOURCES.md`](SOURCES.md)), change history ([`CHANGELOG.md`](CHANGELOG.md)).
>
> **Status:** Phase 1 in progress. Durations below are `[PROPOSAL]` estimates, not commitments.

---

## 1. Phase summary

| Phase | Name | Goal in one sentence | Status |
| --- | --- | --- | --- |
| 1 | Knowledge Base | Make the repository a trustworthy, navigable, bilingual engineering reference. | In progress |
| 2 | Data Engineering | Make public aerospace data ingestible, reproducible and license-clean. | Not started |
| 3 | Aerospace AI | Build a defensible telemetry anomaly-detection and predictive-analytics capability. | Not started |
| 4 | Simulation Lab | Physics, trajectories, orbital propagation and 3D digital twin. | Not started |
| 5 | Aerospace Platform | Integrate everything into one runnable platform with a published learning path. | Not started |

```mermaid
flowchart LR
  P1[Phase 1] --> P2[Phase 2]
  P2 --> P3[Phase 3]
  P2 --> P4[Phase 4]
  P3 --> P5[Phase 5]
  P4 --> P5
```

---

## 2. Phase 1 — Knowledge Base

**Objective:** a newcomer (human or AI) can understand scope, find any topic, and trust every external claim.

| Milestone | Deliverable | Exit criteria (verifiable) |
| --- | --- | --- |
| 1.1 Foundation | `AI_CONTEXT.md`, `AGENTS.md`, `ROADMAP.md`, `ARCHITECTURE.md`, `SOURCES.md`, `CONTRIBUTING.md`, `CHANGELOG.md`, `README.md`, directory tree | All files exist; tree matches `AI_CONTEXT.md` §4.2; zero broken internal links |
| 1.2 Source registry | 13 primary sources + 8 OSS components with class, license, verification date, correction log | Every row has a date and HTTP result; corrections recorded for `github.com/SpaceX`, CelesTrak TLE, NASA API changes |
| 1.3 Discipline overviews | ≥10 pages across `03-SPACE-ENGINEERING/`: propulsion, orbital mechanics, structures, avionics/GNC, comms, thermal, safety | Each page: metadata block, ≥3 cited sources, stated limitations, ES mirror or EN-only flag |
| 1.4 Vehicle dossiers | `01-SPACEX/`: Falcon 9, Falcon Heavy, Starship, Dragon, Starlink | Each dossier cites the relevant user guide or official page; no uncited performance figures |
| 1.5 Agency and reference library | `02-NASA/`, `11-REFERENCES/` indexed | Every entry classified and dated; no mirrored PDFs |
| 1.6 Glossary | ≥60 EN/ES terms in `10-EDUCATION-AND-RESEARCH/glossary/` | Terms used across pages resolve to glossary entries |
| 1.7 Tooling | `tools/check_links.py` and `tools/check_tables.py` (delivered); `tools/check_structure.py`, `markdownlint` config and a CI workflow (pending) | CI fails on a broken link, an inconsistent table or a missing metadata block |

**Dependencies:** none. **Blocks:** all later phases.

---

## 3. Phase 2 — Data Engineering

**Objective:** public data flows into the repository reproducibly, within license and usage-policy limits.

| Milestone | Deliverable | Exit criteria |
| --- | --- | --- |
| 2.1 Registries | `08-DATASETS-AND-APIS/`: dataset registry, API registry, license matrix | Every dataset/API entry: provider, class, license/terms, cadence, auth, rate limits, attribution text |
| 2.2 Orbit ingestion | CelesTrak GP/SupGP client with local cache and freshness tracking | One download per update cycle; CSV format; gzip; stops on non-200; fixtures for offline CI |
| 2.3 NASA client | `api.nasa.gov` client (NeoWs, DONKI, imagery) with key handling | Key via env only; `DEMO_KEY` documented; 1,000 req/h guard; legacy-endpoint deprecation watch list |
| 2.4 Schemas | Versioned telemetry frame and orbital state schemas (JSON Schema + Pydantic/Java records) | Schema versioning rule documented; consumers listed; migration note per change |
| 2.5 Project 01 MVP | Mission Control: ingest, store, query, alert, dashboard | 1 kHz simulated stream for 10 min with zero loss; alert sequence reproducible on replay |
| 2.6 Data quality gates | Validation rules + rejection metrics | Rejected records counted and surfaced; no silent drops |

**Dependencies:** Phase 1. **Blocks:** Phase 3, Phase 4.
**Critical constraint:** CelesTrak policy compliance is a hard gate — violating it can block the project's IP range.

---

## 4. Phase 3 — Aerospace AI

**Objective:** a reproducible, honestly-evaluated anomaly-detection and predictive-analytics capability.

| Milestone | Deliverable | Exit criteria |
| --- | --- | --- |
| 3.1 Dataset | Synthetic telemetry generator + fault taxonomy (labeled) | Reproducible from seed; dataset card with fault modes and rates |
| 3.2 Baselines | PCA residual, isolation forest, per-channel thresholds | Baseline metrics table published; identical evaluation harness as deep models |
| 3.3 Deep model | Autoencoder or sequence model | Beats best baseline on stated metric, or documents why not |
| 3.4 Evaluation harness | Time-based splits, false-alarm budget, detection delay | Metric definitions in code + docs; no random splits on time series; leakage tests pass |
| 3.5 Explainability | Per-alert channel attribution | Each alert exposes contributing channels and residual magnitude |
| 3.6 Serving | FastAPI endpoint + Kafka consumer writing scores | Latency budget met; contract tests; graceful degradation when Kafka is absent |
| 3.7 Model cards | One per shipped model | Training data hash, seed, metrics, limitations, intended use |

**Dependencies:** Phase 2 (schemas + pipeline). **Blocks:** Phase 5.

---

## 5. Phase 4 — Simulation Lab

**Objective:** physically defensible simulation and visualization, with declared fidelity.

| Milestone | Deliverable | Exit criteria |
| --- | --- | --- |
| 4.1 Physics core | 3-DOF/6-DOF integrator, atmosphere, gravity, event detection | Energy/momentum checks; analytical case comparison within stated tolerance |
| 4.2 Vehicle model | Parameterized stages/mass/thrust (no hard-coded constants) | Parameters table with provenance or `SYNTHETIC` label |
| 4.3 Trajectory suite | Ascent to insertion, staging, fairing, SECO events | Regression fixtures pass; determinism verified |
| 4.4 Orbital propagation | SGP4-based tracker + Orekit cross-check | Within stated tolerance of reference; conventions documented (TEME→ECEF, time scales) |
| 4.5 3D environment | Three.js scene, orbit/ground tracks, timeline scrubbing | ≥5,000 objects interactive; visual acceptance checklist passed |
| 4.6 Validation report | Assumptions, regime, tolerances, comparisons | Published per model; "not for flight" statement present |

**Dependencies:** Phase 2. May run in parallel with Phase 3. **Blocks:** Phase 5.

---

## 6. Phase 5 — Aerospace Platform

**Objective:** one coherent, documented platform plus a teaching path.

| Milestone | Deliverable | Exit criteria |
| --- | --- | --- |
| 5.1 Integration | Twin → Kafka → Mission Control + AI scores → dashboards | End-to-end scenario runs from documented steps on a clean machine |
| 5.2 Deployment | Docker Compose for the full stack; optional cloud mapping | One command brings the stack up; no cloud credentials required |
| 5.3 Documentation site | MkDocs or Docusaurus build with bilingual navigation | Builds with zero warnings; top-level pages exist in EN and ES |
| 5.4 Curriculum | Course modules with labs and rubrics | Each module has objectives, prerequisites, lab, assessment |
| 5.5 Release | Tagged `v1.0.0` | `CHANGELOG.md` complete; license resolved; archived snapshot |

**Dependencies:** Phases 3 and 4.

---

## 7. Cross-cutting workstreams

| Workstream | Cadence | Owner |
| --- | --- | --- |
| Source re-verification | Quarterly; ad hoc when a source is reported broken | Maintainer |
| Dependency and license audit | Every dependency change; full audit per phase | Maintainer |
| Bilingual parity check | Per release | Maintainer |
| Broken-link sweep | Weekly (CI) | Automation |
| Backup of ingested public data snapshots | Per dataset update cycle | Automation |

## 8. Risk gates

| Gate | Condition | Response |
| --- | --- | --- |
| G-License | License still unresolved at Phase 5 | Block release; publishing without a license contradicts the project premise |
| G-Policy | CelesTrak (or other provider) policy violation | Stop ingestion; fix client behavior before resuming |
| G-Fidelity | Model without documented assumptions | Block merge |
| G-Reproducibility | Pipeline not runnable from clean checkout | Block milestone completion |

## 9. Change log of this roadmap

| Date | Change |
| --- | --- |
| 2026-11-28 | Initial five-phase plan with milestones and measurable exit criteria. |
