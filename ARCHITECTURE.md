# ARCHITECTURE.md — Technical Architecture and Integration Strategy

> Owns: system decomposition, data flows, schemas, integration contracts, deployment topology, non-functional requirements, ADR index.
> Does not own: vision ([`AI_CONTEXT.md`](AI_CONTEXT.md) §1), milestone planning ([`ROADMAP.md`](ROADMAP.md)), source licensing ([`SOURCES.md`](SOURCES.md)).
>
> Everything below is a **design proposal** (`[PROPOSAL]`) unless marked verified. No component is implemented yet.

---

## 1. Architectural stance

| Principle | Consequence |
| --- | --- |
| **Schema-first integration** | Services communicate through versioned JSON schemas, not shared code. Java and Python stay independently deployable. |
| **Local-first reproducibility** | Every service has a Docker Compose path with mock data. Cloud is a deployment option, not a requirement. |
| **One system of record per entity** | Relational metadata in PostgreSQL, time series in TimescaleDB, raw snapshots in object storage. |
| **Provenance as data** | Every ingested record carries its source id, class and capture time. |
| **Graceful degradation** | Missing Kafka, missing peer service or missing API key reduces functionality but never crashes the stack. |
| **Fidelity declared** | Simulated values carry `model_id` + `model_version` + `assumptions`; they never enter `DATA`-class tables. |

---

## 2. Context diagram

```mermaid
flowchart TB
  subgraph External
    SX[SpaceX public pages]
    NR[NASA APIs / NTRS / software catalog]
    CT[CelesTrak GP / SATCAT]
    ES[ESA and other agencies]
    CM[Community APIs e.g. SpaceX-API]
  end

  subgraph Platform
    ING[Ingestion & adapters]
    K[(Kafka)]
    TWIN[Digital Twin / Simulator<br/>Project 04]
    MC[Mission Control<br/>Project 01]
    AI[AI Telemetry Analyzer<br/>Project 03]
    TRK[Constellation Tracker<br/>Project 02]
    PG[(PostgreSQL)]
    TS[(TimescaleDB)]
    OBJ[(Object storage<br/>raw snapshots)]
    UI[Web dashboards]
  end

  SX --> ING
  NR --> ING
  CT --> ING
  ES --> ING
  CM --> ING
  ING --> OBJ
  ING --> PG
  ING --> TS
  TWIN --> K
  K --> MC
  K --> AI
  AI --> K
  MC --> TS
  MC --> PG
  TRK --> PG
  MC --> UI
  AI --> UI
  TRK --> UI
```

---

## 3. Component responsibilities

| Component | Owns | Does not own | Technology |
| --- | --- | --- | --- |
| **Adapters / ingestion** | Fetching, validating, normalizing and stamping provenance on external data | Business logic, alerting | Python (CelesTrak, NASA), scheduled jobs |
| **Kafka event bus** | Ordered, replayable stream of telemetry frames, orbital states, alerts | Long-term storage, query | Apache Kafka |
| **Mission Control service** | Mission/session metadata, ingest validation, alert rules, query API | Physics, ML inference | Java 17+, Spring Boot |
| **AI service** | Feature windows, model inference, anomaly scores, explanations | Alert lifecycle, raw storage | Python, PyTorch, FastAPI |
| **Tracker service** | Propagation, pass prediction, constellation analytics | Visualization rendering | Python, FastAPI, SGP4-class library |
| **Digital twin** | Physics integration, trajectory events, twin state | Long-term analytics | Python core (+ optional C++ kernel) |
| **Web clients** | Rendering, interaction, time control | Data ownership | React, TypeScript, Three.js / CesiumJS |
| **TimescaleDB** | Telemetry and orbital state history | Missions metadata, rules | PostgreSQL + TimescaleDB |
| **PostgreSQL** | Missions, vehicles, satellites, rules, provenance registry | High-rate time series | PostgreSQL |
| **Object storage** | Immutable raw snapshots of external sources | Query workload | S3-compatible (MinIO locally) |

---

## 4. Integration contracts

### 4.1 Telemetry frame (proposal v0.1)

```json
{
  "schema_version": "telemetry.frame/0.1",
  "frame_id": "0f3c9a1e-6b2d-4f8a-9c1d-2e7b5a4c8d10",
  "vehicle_id": "sim-f9-01",
  "mission_id": "sim-ascent-001",
  "timestamp_utc": "2026-11-28T14:32:10.250Z",
  "source": { "id": "simulator", "class": "ORIGINAL" },
  "sequence": 148230,
  "channels": {
    "altitude_m": 41250.5,
    "velocity_ms": 1284.2,
    "acceleration_ms2": 21.4,
    "thrust_kn": 7605.0,
    "propellant_mass_kg": 312400.0,
    "pitch_deg": 62.1,
    "dynamic_pressure_pa": 28450.0
  },
  "quality": { "valid": true, "flags": [] }
}
```

Rules: `timestamp_utc` is UTC ISO-8601 with milliseconds; `sequence` is strictly increasing per `vehicle_id`; channels use unit-suffixed names; unknown channels are allowed but must be declared in the schema registry; `quality.flags` carries `out_of_range`, `stale`, `interpolated`, `synthetic`.

### 4.2 Orbital state (proposal v0.1)

```json
{
  "schema_version": "orbit.state/0.1",
  "object_id": "norad:44713",
  "epoch_utc": "2026-11-28T12:00:00.000Z",
  "frame": "TEME",
  "representation": "state_vector",
  "position_m": [6828137.2, -912345.6, 1210333.4],
  "velocity_ms": [1204.31, 6871.02, 3312.55],
  "elements": {
    "semi_major_axis_m": 6900000.0,
    "eccentricity": 0.0004,
    "inclination_deg": 53.0,
    "raan_deg": 112.4,
    "arg_perigee_deg": 78.1,
    "mean_anomaly_deg": 281.9
  },
  "source": { "id": "celestrak-gp", "class": "DATA", "retrieved_utc": "2026-11-28T12:05:11.000Z" },
  "quality": { "element_set_epoch_age_s": 1751, "propagator": "sgp4", "propagator_version": "pin-me" }
}
```

Rules: `frame` and time scale are mandatory; `element_set_epoch_age_s` is exposed so consumers can judge freshness; TLE is **not** the storage model (6-digit catalog numbers cannot be represented — see [`SOURCES.md`](SOURCES.md) correction C2).

### 4.3 Alert event (proposal v0.1)

```json
{
  "schema_version": "alert.event/0.1",
  "alert_id": "al_20261128_143210_0042",
  "mission_id": "sim-ascent-001",
  "rule_id": "rp-thrust-drop",
  "severity": "warning",
  "state": "open",
  "raised_utc": "2026-11-28T14:32:10.400Z",
  "evidence": { "channel": "thrust_kn", "observed": 6905.1, "threshold": 7200.0, "window_s": 2.0 },
  "attribution": { "model_id": null, "channels": [] }
}
```

Lifecycle: `open → acknowledged → resolved` (or `suppressed`). Every transition is appended to an audit table; alerts are never deleted.

### 4.4 Contract rules

1. Schemas are additive within a minor version; breaking changes require a major version and a migration note.
2. Consumers must ignore unknown fields.
3. Producers stamp `source.id`, `source.class` and retrieval time.
4. Schema files live in `08-DATASETS-AND-APIS/data-engineering/schemas/` and are the single source of truth for both Python and Java types.
5. Contract tests run in CI against generated types.

---

## 5. Data architecture

### 5.1 Storage layout

| Store | Content | Retention | Key design |
| --- | --- | --- | --- |
| PostgreSQL | Missions, vehicles, satellites, alert rules, provenance registry, users | Indefinite | Foreign keys to vehicle/mission |
| TimescaleDB `telemetry` hypertable | Numeric channels | 90 days hot, then compressed | `(vehicle_id, timestamp_utc)` |
| TimescaleDB `orbit_state` hypertable | Propagated states | 30 days | `(object_id, epoch_utc)` |
| Object storage `raw/{provider}/{dataset}/{date}/` | Immutable source snapshots | Per provider policy | Content hash in filename |
| MongoDB (candidate) | Raw API response bodies, document metadata | Per dataset | Flexible documents |

### 5.2 Ingestion pipeline

```mermaid
flowchart LR
  A[Scheduler] --> B[Fetch]
  B --> C{HTTP 200?}
  C -- no --> D[Stop + alert + record]
  C -- yes --> E[Validate schema/units/ranges]
  E --> F{Valid?}
  F -- no --> G[Quarantine + count rejection]
  F -- yes --> H[Snapshot to object storage]
  H --> I[Publish to Kafka / upsert DB]
  I --> J[Metrics + freshness]
```

Non-negotiables: respect provider rate limits and update cadence; stop on non-200 (CelesTrak explicitly requires this); never re-request a failing URL in a loop; count and surface rejections.

### 5.3 Provenance record

Every dataset entry carries: provider, dataset name, class, URL, retrieval timestamp, HTTP status, license/terms, attribution text, update cadence, schema version, checksum. This record is what makes the repository auditable.

---

## 6. Deployment topology

| Environment | Purpose | Composition |
| --- | --- | --- |
| **Local (default)** | Development, CI, education | Docker Compose: Kafka (KRaft), PostgreSQL + TimescaleDB, MinIO, service containers, web dev server |
| **Single-node (optional)** | Classroom/demo | Compose profile with reduced retention and mock external APIs |
| **Cloud (Phase 5)** | Public demo | Managed equivalents: MSK/Event Hubs, RDS/Timescale Cloud, S3/Blob/GCS, container runtime |

Portability mapping is documented per provider in `08-DATASETS-AND-APIS/data-engineering/`. No service may require a cloud-only API to start.

---

## 7. Non-functional requirements

| ID | Requirement | Target | Verification |
| --- | --- | --- | --- |
| NFR-1 | Ingest throughput | 1,000 frames/s sustained (aggregate) | Load test |
| NFR-2 | Alert latency | p95 < 500 ms from frame ingest to alert event | Instrumented test |
| NFR-3 | Query latency | p95 < 300 ms for 1-hour window, 1 s buckets | Benchmark |
| NFR-4 | Visualization | ≥30 FPS with 5,000 satellites; ≥50 FPS for single-vehicle twin | Frame-time profiling |
| NFR-5 | Startup | Full local stack ready in < 5 min on a laptop | Timed run |
| NFR-6 | Reproducibility | Deterministic outputs at fixed seed and dataset hash | CI determinism test |
| NFR-7 | Observability | Structured logs, health endpoints, key metrics exposed | Actuator/prometheus endpoint check |
| NFR-8 | Portability | Linux/macOS/Windows via Docker | CI matrix |

---

## 8. Security and configuration

- Secrets only via environment variables; `.env.example` documents every key with a placeholder.
- No credentials in notebooks, tests or fixtures; recorded HTTP fixtures must be scrubbed.
- Least-privilege API keys (NASA key is per-user; never shared in the repository).
- Dependency updates reviewed for license compatibility before merge (§13 of `AI_CONTEXT.md`).

---

## 9. ADR index

ADRs will live in `docs/adr/`. Planned initial records:

| ADR | Decision | Status |
| --- | --- | --- |
| 0001 | Use schema-first integration between Java and Python services | Proposed |
| 0002 | PostgreSQL + TimescaleDB instead of a dedicated TSDB | Proposed |
| 0003 | Kafka as the only cross-service event channel | Proposed |
| 0004 | Three.js as default renderer, CesiumJS for globe-accurate views | Proposed |
| 0005 | SGP4 for constellation-scale propagation, Orekit for high-fidelity cross-checks | Proposed |
| 0006 | Synthetic-first data strategy for AI work | Proposed |
| 0007 | Repository license selection | Blocked (open question Q1) |

---

## 10. Extension points

| Extension | Where it plugs in | Constraint |
| --- | --- | --- |
| New external data provider | Adapter + registry entry | Must publish class, license, cadence |
| New ML model | AI service behind the same scoring contract | Model card required |
| New physics model | Twin physics interface | Assumptions + validation required |
| Alternative UI | Consume OpenAPI + WebSocket/SSE contracts | No backend change |
| Real-time hardware feed | Kafka producer conforming to telemetry schema | Must be `ORIGINAL` or clearly public data |
