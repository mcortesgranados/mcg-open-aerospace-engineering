# 03 — Space Engineering

> Status: scaffold · Class: `ORIGINAL` explanations grounded in `DOCS` sources · Verified: 2026-11-28

Operator-independent engineering disciplines. If a page would make sense regardless of whether the vehicle is Falcon, Starship or Ariane, it belongs here.

## Subdirectories

| Directory | Core questions | Typical artifacts |
| --- | --- | --- |
| [`propulsion/`](propulsion/) | How is thrust produced, controlled and measured? What do cycles, propellants and nozzle geometry imply? | Cycle comparisons, thrust/Isp definitions, chamber/nozzle relations, ground-test data interpretation |
| [`orbital-mechanics/`](orbital-mechanics/) | How do bodies move, and how do we change that motion? | Two-body derivation, Kepler element conversions, perturbation survey, maneuver and transfer math, constellation geometry |
| [`structures-and-materials/`](structures-and-materials/) | What loads must the vehicle survive, and with what margin? | Load paths, tank pressure/stability, composite trade-offs, fatigue and fracture-control concepts |
| [`avionics-and-gnc/`](avionics-and-gnc/) | How does the vehicle know its state and act on it? | Flight computer architecture, sensor models, navigation filters, guidance laws, actuator dynamics |
| [`communications/`](communications/) | How does data get to and from the vehicle? | Link budgets, modulation/coding, ground stations, inter-satellite links, latency/throughput trade-offs |
| [`thermal-and-fluids/`](thermal-and-fluids/) | How is heat managed and propellant handled? | Reentry heating, TPS concepts, cryogenic management, feed-system transients |
| [`safety-and-reliability/`](safety-and-reliability/) | How do we reason about failure? | FMEA/FTA methods, redundancy concepts, range safety, human-rating logic, anomaly taxonomy |

## Page standard

Every discipline page follows the same structure so that the corpus stays comparable:

```text
1. Purpose and scope
2. Core definitions and units
3. Governing relations (with assumptions)
4. Engineering practice: how this is used in real vehicles
5. Worked example with numbers and units
6. Limitations and common misconceptions
7. Sources (≥3, verified)
```

## Quality bar

| Requirement | Detail |
| --- | --- |
| Units | SI first; every symbol defined; unit-suffixed variable names in code |
| Assumptions | Explicit for every equation (e.g., "two-body, no drag, spherical Earth") |
| Numbers | Worked examples use round inputs and state the model used |
| Fidelity | Any numeric model states its valid regime |
| Sources | At least three verified references per page; textbook citations by edition |
| Bilingual | Each substantive page has an ES mirror or an explicit EN-only flag |

## What does not belong here

- Vehicle-specific claims (those go to [`01-SPACEX/`](../01-SPACEX/) with a cited source).
- Software evaluations (→ [`05-OPEN-SOURCE-SOFTWARE/`](../05-OPEN-SOURCE-SOFTWARE/)).
- Tutorials that are really course material (→ [`10-EDUCATION-AND-RESEARCH/`](../10-EDUCATION-AND-RESEARCH/)).

## Sources

Discipline pages cite primary literature: NASA NTRS reports, agency handbooks, standards where publicly available, and peer-reviewed papers. All citations must be registered in [`SOURCES.md`](../SOURCES.md) when they are recurring references; one-off paper citations are acceptable inline with full bibliographic data.
