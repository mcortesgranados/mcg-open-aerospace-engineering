# 07 — Simulation and Modeling

> Status: scaffold · Class: `ORIGINAL` · Verified: 2026-11-28

Physics, trajectories, twins and visualization. Every model here must declare its fidelity, assumptions and valid regime.

## Subdirectories

| Directory | Scope | Key outputs |
| --- | --- | --- |
| [`flight-dynamics/`](flight-dynamics/) | 3-DOF/6-DOF integrators, atmosphere, gravity, event detection | State histories, event timelines, energy audits |
| [`digital-twins/`](digital-twins/) | Twin architecture, state estimation, synchronization with telemetry | Twin state, divergence metrics |
| [`3d-visualization/`](3d-visualization/) | Globe rendering, orbit and ground tracks, vehicle attitude display | Interactive scenes |
| [`cfd-and-thermal/`](cfd-and-thermal/) | External flow, plume effects, thermal margins | Trade studies, margin tables |
| [`mission-design/`](mission-design/) | Delta-v budgets, staging trades, ascent/entry profiles | Design cases, sensitivity analysis |

## Fidelity declaration (mandatory per model)

```markdown
| Field | Value |
| --- | --- |
| Model id / version | f9-ascent-3dof / 0.1 |
| Equations | <list> |
| Assumptions | spherical rotating Earth / exponential atmosphere / constant thrust ... |
| Validity regime | ascent below 80 km, Mach < 5 |
| Numerical method | RK4, fixed 10 ms step |
| Validated against | <published case or reference implementation, tolerance> |
| Known limitations | no wind, no bending modes, no slosh |
| Not for flight | yes |
```

A model without this block is treated as incomplete and cannot be merged.

## Numerical hygiene

| Practice | Rule |
| --- | --- |
| Units | SI internally; conversion at boundaries only |
| Time | UTC with explicit scale; monotonic integration variable |
| Determinism | Fixed seed, fixed step or documented adaptive tolerance |
| Conservation checks | Energy/momentum audits for unforced phases |
| Regression fixtures | Trajectory snapshots with tolerances, not exact equality |
| Event handling | Explicit event functions with root-finding, never step-count heuristics |

## What belongs here

- Physics code, notebooks and validation reports.
- Renderer code for engineering visualization.
- Sensitivity and trade studies with parameter provenance.

## What does not belong here

- ML models (→ [`06-ARTIFICIAL-INTELLIGENCE/`](../06-ARTIFICIAL-INTELLIGENCE/)).
- Orbital element ingestion (→ [`08-DATASETS-AND-APIS/`](../08-DATASETS-AND-APIS/)).
- Full applications with UI and deployment (→ [`09-ENGINEERING-PROJECTS/`](../09-ENGINEERING-PROJECTS/)).

## Sources

- Project 04 specification — [`09-ENGINEERING-PROJECTS/04-rocket-digital-twin/`](../09-ENGINEERING-PROJECTS/04-rocket-digital-twin/)
- Orekit (Apache-2.0, verified 2026-11-28) for high-fidelity cross-checks — <https://github.com/CS-SI/Orekit>
- Three.js (MIT) and CesiumJS (Apache-2.0) for rendering — see [`SOURCES.md`](../SOURCES.md) §3
