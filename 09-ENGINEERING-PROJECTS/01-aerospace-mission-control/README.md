# Project 01 — Aerospace Mission Control

> Status: specified (not implemented) · Class: `ORIGINAL` · Phase: 2 · Verified: 2026-11-28
>
> **Independent educational project. Not an official SpaceX system. Not for operational use.**

A mission monitoring and analytics platform: ingest telemetry, validate and normalize it, evaluate alert rules, visualize mission state, and replay history.

---

## 1. Purpose

Demonstrate the full path of ground-segment software: high-rate ingest → time-series storage → query API → rule-based alerting → operator dashboard → post-mission replay. The engineering lesson is **data integrity under rate**, not UI polish.

## 2. Architecture

```mermaid
flowchart LR
  SIM[Telemetry simulator] -->|telemetry.frame/0.1| K[(Kafka: telemetry.raw)]
  K --> ING[Ingest service<br/>validate · normalize · enrich]
  ING --> TS[(TimescaleDB telemetry)]
  ING --> PG[(PostgreSQL metadata)]
  ING -->|rules| AL[Alert engine]
  AL -->|alert.event/0.1| KA[(Kafka: alerts.events)]
  AL --> PG
  Q[Query service] --> TS
  Q --> PG
  API[REST + SSE] --> WEB[React dashboard]
  Q --> API
  AL --> API
```

Layering rule: the ingest service never serves queries; the query service never validates frames; the alert engine owns only rule evaluation and alert lifecycle.

## 3. Technologies

| Layer | Choice | Why |
| --- | --- | --- |
| Language / runtime | Java 17+ | Explicit domain models, strong typing at the ingest boundary |
| Framework | Spring Boot 3.x | Validation, actuator metrics, DI, testing support |
| Messaging | Apache Kafka | Replayable, ordered per vehicle key |
| Time series | PostgreSQL + TimescaleDB | SQL + time bucketing + compression |
| Metadata | PostgreSQL | Referential integrity for missions/vehicles/rules |
| Frontend | React + TypeScript | Typed telemetry models, fast iteration |
| Tests | JUnit 5 + Testcontainers | Real Kafka/Postgres boundaries in CI |
| Packaging | Docker Compose | One-command local stack |

## 4. Data sources

| Source | Class | Notes |
| --- | --- | --- |
| Synthetic telemetry generator (bundled) | `ORIGINAL` | Default; deterministic seeds; labeled synthetic everywhere |
| Public launch telemetry transcriptions | `DOCS` | Optional; only if provenance and permission are documented; must be labeled |
| — | — | **No proprietary or export-controlled telemetry.** |

## 5. Functional requirements

| ID | Requirement | Acceptance |
| --- | --- | --- |
| FR-1 | Ingest telemetry frames at ≥1,000 frames/s aggregate | Load test sustains rate for 10 min with zero loss |
| FR-2 | Schema validation with explicit units and ranges | Invalid frames rejected and counted, never silently dropped |
| FR-3 | Ordering per `vehicle_id` | Out-of-order frames detected via `sequence` and reported |
| FR-4 | Time-bucketed queries (1 s / 10 s / 1 m) with downsampling | p95 < 300 ms for a 1-hour window |
| FR-5 | Declarative alert rules: threshold, rate-of-change, persistence | Rule unit tests cover boundary and debounce cases |
| FR-6 | Alert lifecycle with audit trail (`open → ack → resolve`, plus `suppressed`) | Every transition persisted with actor and timestamp |
| FR-7 | Live dashboard at 10 Hz UI refresh | Sustained without memory growth |
| FR-8 | Mission replay from stored windows | Replay of a recorded window reproduces the identical alert sequence |
| FR-9 | Provenance on every stream | `source.id`, `source.class`, retrieval time present |
| FR-10 | Health and metrics endpoints | `/actuator/health`, Prometheus metrics exposed |

## 6. Directory structure

```text
01-aerospace-mission-control/
├── README.md
├── docker-compose.yml
├── .env.example
├── backend/
│   ├── pom.xml
│   ├── common/          # domain records, units, schema models
│   ├── ingest/          # Kafka consumer, validation, normalization
│   ├── query/           # REST + SSE, time-bucket queries
│   ├── alerts/          # rule engine, lifecycle, audit
│   └── src/test/        # unit + Testcontainers integration tests
├── frontend/
│   ├── package.json
│   └── src/             # dashboard, charts, alert console
├── simulator/
│   └── simulator.py     # deterministic telemetry producer
├── infra/
│   ├── db/migration/    # Flyway migrations
│   └── kafka/           # topic creation scripts
└── docs/
    ├── architecture.md
    ├── api.md
    ├── alert-rules.md
    └── runbook.md
```

## 7. Roadmap

| Milestone | Deliverable | Exit criteria |
| --- | --- | --- |
| M1 | Domain model + schema + simulator | Frames validate; simulator reproducible by seed |
| M2 | Ingest + storage | 1 kHz for 10 min, zero loss, rejections counted |
| M3 | Query API | p95 latency target met; OpenAPI published |
| M4 | Dashboard | Live view at 10 Hz; replay view functional |
| M5 | Alert engine | Rule tests pass; alert lifecycle audited |
| M6 | Hardening | Load test, failure injection (Kafka down, DB slow), runbook complete |

## 8. Testing strategy

| Level | Scope | Tooling |
| --- | --- | --- |
| Unit | Validation, unit normalization, rule evaluation, bucketing | JUnit 5 |
| Integration | Kafka consume → DB write; query API → DB | Testcontainers |
| Contract | OpenAPI schema vs. client types | Schema validation + generated TS types |
| Performance | Sustained ingest, query latency | Gatling/k6 |
| Determinism | Replay produces identical alert sequence | Fixture-based replay test |

No live external calls in CI; fixtures only.

## 9. Documentation requirements

- Architecture diagram and module responsibilities.
- OpenAPI specification, versioned with the API.
- Telemetry schema reference (link to `08-DATASETS-AND-APIS/data-engineering/`).
- Alert-rule reference with examples and edge cases.
- Operations runbook: start, stop, reset, inspect, recover.
- ADRs for storage and messaging decisions.
- Spanish README (`README.es.md`) summarizing purpose and quickstart.
