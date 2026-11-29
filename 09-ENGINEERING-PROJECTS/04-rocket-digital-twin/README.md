# Project 04 — Rocket Digital Twin

> Status: specified (not implemented) · Class: `ORIGINAL` · Phase: 4 · Verified: 2026-11-28
>
> **Independent educational project. Not an official SpaceX system. Simplified physics; not flight-representative; not for operational use.**

A 3D simulation environment combining flight physics, trajectory generation, state synchronization and engineering visualization.

---

## 1. Purpose

Build a twin that is *useful rather than impressive*: a parameterized vehicle model, a documented integrator, event detection that matches engineering practice, and a 3D view that shows the same numbers as the plots.

## 2. Architecture

```mermaid
flowchart LR
  VM[Vehicle model<br/>params + provenance] --> PHYS[Physics core<br/>integrator · atmosphere · gravity]
  EV[Event detector<br/>MECO · staging · fairing · SECO] --> PHYS
  PHYS --> BUS[State bus]
  BUS --> TWIN[Twin service<br/>state history · derived quantities]
  BUS --> K[(Kafka telemetry.frames)]
  TWIN --> WS[WebSocket / SSE]
  WS --> WEB[Three.js scene + plots]
  EXT[External telemetry] --> TWIN
  TWIN --> DIV[Divergence indicator]
```

The twin runs in two modes: **simulation** (self-generated state) and **mirror** (state compared against external telemetry with a divergence metric).

## 3. Technologies

| Layer | Choice | Note |
| --- | --- | --- |
| Physics | Python + NumPy/SciPy | C++ kernel only if profiling proves a need |
| Events | Root-finding on event functions | No step-count heuristics |
| Cross-check | Orekit (Apache-2.0) for orbital-phase validation | External reference |
| Transport | In-process (single user) or Kafka + WebSocket | Graceful degradation |
| Renderer | Three.js | Custom scenes, vehicle models |
| UI | React + TypeScript | Timeline scrubbing, engineering overlays |
| Assets | glTF models with license recorded | No proprietary geometry |

## 4. Data sources

| Source | Class | Notes |
| --- | --- | --- |
| Vehicle parameters | `DOCS` (cited) or `SYNTHETIC` (labeled) | Any public figure cites the Falcon Payload User's Guide or an official page; otherwise synthetic |
| Trajectory fixtures | `ORIGINAL` | Generated, versioned, used for regression |
| External telemetry for mirror mode | `ORIGINAL`/`DOCS` | Must be labeled; synthetic by default |

**No claim of flight fidelity.** Every parameter table states its provenance.

## 5. Functional requirements

| ID | Requirement | Acceptance |
| --- | --- | --- |
| FR-1 | Parameterized vehicle model (stages, dry/propellant mass, thrust curve, area, drag) | No hard-coded constants in physics code |
| FR-2 | Integrator with selectable method and documented error | RK4 fixed-step + adaptive comparison report |
| FR-3 | Ascent to insertion with event detection | MECO, staging, fairing jettison, SECO detected within one step of the true root |
| FR-4 | Telemetry-like outputs | altitude, velocity, acceleration, attitude, dynamic pressure at fixed rate |
| FR-5 | 3D replay with timeline scrubbing | Deterministic frame mapping between time and state |
| FR-6 | Engineering overlays synchronized to the 3D view | Thrust/mass/q plots share the same time cursor |
| FR-7 | Twin divergence indicator in mirror mode | Numeric + visual delta with configurable threshold |
| FR-8 | Assumptions and validity block emitted with every run | Present in output metadata |

## 6. Directory structure

```text
04-rocket-digital-twin/
├── README.md
├── pyproject.toml
├── physics/
│   ├── integrators.py
│   ├── atmosphere.py          # model id + validity regime
│   ├── gravity.py
│   ├── vehicle.py             # parameterized stages
│   └── events.py
├── twin/
│   ├── state_bus.py
│   ├── history.py
│   └── divergence.py
├── web/
│   └── src/                   # Three.js scene + overlays
├── assets/
│   └── models/                # glTF + LICENSE notes
├── tests/
│   ├── test_energy.py
│   ├── test_events.py
│   └── fixtures/              # trajectory snapshots with tolerances
└── docs/
    ├── physics.md             # equations + assumptions
    ├── parameters.md          # provenance table
    └── validation.md          # comparisons and tolerances
```

## 7. Roadmap

| Milestone | Deliverable | Exit criteria |
| --- | --- | --- |
| M1 | Vehicle model + 1D vertical ascent | Energy audit passes; units consistent |
| M2 | Full 2D/3D ascent + event detection | Events within one step of root; staging mass bookkeeping correct |
| M3 | 3D scene | Vehicle + trajectory rendered; ≥50 FPS single vehicle |
| M4 | Replay + overlays | Time cursor consistent across 3D and plots |
| M5 | Twin mirror mode | Divergence indicator responds to injected offset |
| M6 | Validation study | Comparison against analytical cases and Orekit for orbital phase |

## 8. Testing strategy

| Level | Scope | Method |
| --- | --- | --- |
| Physics invariants | Energy/momentum in unforced phases | Numerical audit with tolerance |
| Analytical cases | Vacuum ballistic, constant-thrust vertical | Closed-form comparison |
| Event detection | Root accuracy, no missed events | Synthetic cases with known roots |
| Regression | Trajectory fixtures | Snapshot comparison with tolerance |
| Determinism | Same seed/params → same trajectory | Bitwise-comparable state hash |
| Visual | Rendering acceptance | Checklist + screenshot review |

## 9. Documentation requirements

- `physics.md`: equation set, integrator, assumptions, validity regime.
- `parameters.md`: every parameter with source or `SYNTHETIC` label.
- `validation.md`: comparisons, tolerances, discrepancies explained.
- User guide for the 3D environment (controls, overlays, replay).
- Explicit "not for flight" statement in README and in output metadata.
- Spanish README (`README.es.md`).
