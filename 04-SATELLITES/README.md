# 04 — Satellites

> Status: scaffold · Class: `DOCS` + `DATA` + `ORIGINAL` · Verified: 2026-11-28

Satellite systems from three angles: the constellation as a system, the platform as a vehicle, and the ground/space segment that tracks and talks to it.

## Subdirectories

| Directory | Scope | Data dependencies |
| --- | --- | --- |
| [`constellations/`](constellations/) | Shell design, phasing, coverage, capacity, orbital planes, deorbit considerations | Public element sets; published constellation descriptions |
| [`satellite-platforms/`](satellite-platforms/) | Bus subsystems: power, ADCS, propulsion, thermal, data handling, payload accommodation | Public mission documentation |
| [`ground-segment/`](ground-segment/) | Gateways, antennas, modems, telemetry ingest, network topology, latency budget | Published service descriptions; original analysis |
| [`tracking-and-orbits/`](tracking-and-orbits/) | Element sets, propagation, frame and time-scale conventions, pass prediction, conjunction screening | CelesTrak GP/SupGP, SATCAT, SOCRATES |

## Orbital data rules (bind this whole directory)

1. **TLE is not the internal model.** CelesTrak exhausted 5-digit catalog numbers on 2026-07-11; objects numbered 100000+ cannot be distributed in TLE. Use CelesTrak CSV/JSON GP formats and an internal state-vector/element model.
2. **Honor the usage policy.** CSV over JSON, gzip/brotli, one download per update cycle (GP: 2 h), stop immediately on any non-200 response. See [`SOURCES.md`](../SOURCES.md#s10--celestrak).
3. **Expose freshness.** Every consumer must display element-set epoch age; a stale orbit is a wrong orbit.
4. **State frames and time scales.** TEME for SGP4 input/output; document every conversion (TEME → ECEF → geodetic) and every time scale (UTC, TAI, TT, GPS).
5. **Separate measured from propagated.** Observed data and propagated states are stored and labeled differently.

## Page standard

| Section | Content |
| --- | --- |
| Purpose | What engineering question the page answers |
| System context | Where this fits in space/ground segment |
| Parameters and conventions | Frames, units, time scales, ranges |
| Quantitative content | Tables, budgets, geometry, with stated assumptions |
| Validation | How numbers were checked (reference implementation, published vector, tolerance) |
| Limitations | Regime of validity, known inaccuracies |
| Sources | Verified references |

## What does not belong here

- Launch-vehicle material (→ [`01-SPACEX/`](../01-SPACEX/) or [`03-SPACE-ENGINEERING/propulsion/`](../03-SPACE-ENGINEERING/propulsion/)).
- Operational conjunction warnings presented as a service — this repository is educational.
- Scraped satellite catalogs committed as data (only fixtures and retrieval scripts).

## Sources

- CelesTrak GP/SupGP, SATCAT, SOCRATES — <https://celestrak.org/> (`DATA`, verified 2026-11-28; usage policy updated 2026-11-16)
- Starlink service and coverage information — <https://www.starlink.com/> (`OFFICIAL`, verified 2026-11-28)
- Full records: [`SOURCES.md`](../SOURCES.md) §2 (S2, S10)
