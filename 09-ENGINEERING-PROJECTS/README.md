# 09 — Engineering Projects

> Status: specified, not implemented · Class: `ORIGINAL` · Verified: 2026-11-28

Four independent, runnable projects that turn the repository's knowledge into working engineering software.

> **All four are independent educational and research projects. None is an official SpaceX, NASA or ESA system. Models are simplified and not flight-representative.**

## Index

| # | Project | Stack | Teaches | Phase |
| --- | --- | --- | --- | --- |
| 01 | [Aerospace Mission Control](01-aerospace-mission-control/) | Java 17 · Spring Boot · Kafka · PostgreSQL/TimescaleDB · React | Ground-segment architecture, telemetry ingest, alerting, replay | 2 |
| 02 | [Starlink Constellation Tracker](02-starlink-constellation-tracker/) | Python · FastAPI · SGP4 · Three.js | Orbital data handling, propagation, constellation geometry, 3D visualization | 4 |
| 03 | [AI Rocket Telemetry Analyzer](03-ai-rocket-telemetry-analyzer/) | Python · PyTorch · scikit-learn · FastAPI · Kafka | Anomaly detection, evaluation discipline, explainability, model serving | 3 |
| 04 | [Rocket Digital Twin](04-rocket-digital-twin/) | Python · Three.js | Flight dynamics, event detection, digital-twin synchronization, 3D engineering views | 4 |
| 05 | [NASA Repository Registry](05-nasa-repository-registry/) | Spring Boot · React · UCanAccess | Typed API over the Access registry, dynamic query UI, snapshot semantics | 2 |

## Shared rules

| Rule | Detail |
| --- | --- |
| Standalone | Each project runs from its own directory with a documented command, without requiring its peers. |
| Local-first | Docker Compose path with mock or synthetic data; no cloud account required. |
| Data declared | Every project README lists its data sources with class and license/terms. |
| Tests required | Unit tests plus at least one integration test at a real boundary. |
| Determinism | Fixed seeds and fixture-based tests; no live network calls in CI. |
| Fidelity declared | Simulation and synthetic data are labeled as such at every output. |
| Schema contracts | Cross-project communication uses the schemas in [`ARCHITECTURE.md`](../ARCHITECTURE.md) §4. |

## Integration (optional, Phase 5)

```mermaid
flowchart LR
  T[04 Digital Twin] -->|telemetry frames| K[(Kafka)]
  K --> MC[01 Mission Control]
  K --> AI[03 AI Analyzer]
  AI -->|scores| MC
  TR[02 Tracker] -->|orbital states| MC
  MC --> UI[Dashboards]
```

Each project must degrade gracefully when a peer is absent.

## Status tracking

Phase-level status lives in [`ROADMAP.md`](../ROADMAP.md). Do not restate milestone status in individual project READMEs — link to the roadmap instead.
