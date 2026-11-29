# AI_CONTEXT.md — Foundational Context for Open Aerospace Engineering

> **Repository:** `open-aerospace-engineering` (`mcortesgranados/mcg-open-aerospace-engineering`)
> **Document role:** Single source of truth and persistent development memory for humans and AI coding agents.
> **Status:** Baseline v1.5 — established 2026-11-28, last revised 2026-11-29.
> **Language:** English (primary). Spanish summary in [Appendix A](#appendix-a--resumen-en-español).
> **Read this file completely before modifying the repository.**

---

## 0. How to Use This Document

This file is not a marketing description. It is the **operational context layer** for the project: vision, scope boundaries, architecture, technology decisions, verified sources, engineering projects, roadmap, and the rules that any AI agent or contributor must follow.

| If you need to… | Read |
| --- | --- |
| Understand what the project is and is not | §1, §2 |
| Know where a file belongs | §4, §12 |
| Choose a technology | §5 |
| Cite or verify an external source | §6 and [`SOURCES.md`](SOURCES.md) |
| Work on a concrete engineering project | §7 and the project folder under `09-ENGINEERING-PROJECTS/` |
| Know what to build next | §8 and [`ROADMAP.md`](ROADMAP.md) |
| Know how to write docs bilingually | §9 |
| Know the mandatory rules for AI agents | §10 and [`AGENTS.md`](AGENTS.md) |
| Understand integration between components | [`ARCHITECTURE.md`](ARCHITECTURE.md) |

**Evidence convention used throughout this repository:**

| Marker | Meaning |
| --- | --- |
| `[VERIFIED: YYYY-MM-DD]` | Checked against the live source on that date; URL and content confirmed. |
| `[DOCUMENTED]` | Stated in an official document or primary source, but not re-checked this session. |
| `[PROPOSAL]` | Design decision proposed by this project; not an external fact. |
| `[ASSUMPTION]` | Working assumption that must be validated before being treated as fact. |
| `[UNVERIFIED]` | Referenced but not confirmed; must not be presented as fact. |

**Hard rule:** never upgrade a `[PROPOSAL]`, `[ASSUMPTION]` or `[UNVERIFIED]` item to a factual statement without evidence recorded in [`SOURCES.md`](SOURCES.md).

---

## 1. Project Vision

**Open Aerospace Engineering** is a public, bilingual (English/Spanish) aerospace engineering knowledge base, open-source software laboratory and AI research sandbox.

Its purpose is to make aerospace engineering **legible, reproducible and teachable** by connecting four things that are normally separated:

1. **Knowledge** — official documentation, technical reports and public datasets, correctly attributed.
2. **Software** — open-source tools, libraries and original implementations that actually run.
3. **Data** — public APIs and datasets with explicit provenance, licensing and update cadence.
4. **Intelligence** — machine learning, simulation and visualization applied to real aerospace problems.

### 1.1 Target audiences

| Audience | What they need from the repository |
| --- | --- |
| Engineering students | Structured learning paths, worked examples, glossary, reproducible notebooks. |
| Software engineers entering aerospace | Domain models, telemetry schemas, orbital mechanics primitives, realistic project briefs. |
| Researchers | Curated references, dataset provenance, baseline implementations to extend. |
| AI coding agents | This file: scope, rules, conventions, current state, next actions. |
| Educators | Bilingual material, project-based assignments, assessment-ready deliverables. |

### 1.2 Design principles

| # | Principle | Consequence |
| --- | --- | --- |
| P1 | **Provenance over volume** | Every external claim, dataset and code artifact carries a URL and a verification date. A smaller, verified corpus beats a larger, unverifiable one. |
| P2 | **Reproducibility over demonstration** | Examples must run from a clean environment with pinned dependencies. Screenshots are not evidence; runnable code is. |
| P3 | **Separation of categories** | Official information, open-source code, public documentation, datasets, community projects and original research are never mixed into one undifferentiated category (§3). |
| P4 | **Bilingual by structure, not by translation drift** | English is canonical; Spanish mirrors the same structure with the same technical identifiers (§9). |
| P5 | **Simulation must declare its fidelity** | Every model states its assumptions, valid regime and known limitations. No simulation output is presented as flight data. |
| P6 | **No implied affiliation** | Nothing in this repository is an official SpaceX, NASA, ESA or JPL product (§14). |
| P7 | **Additive change** | Extend existing structure and content instead of replacing it; document every structural change (§8.4, §12.5). |

### 1.3 Non-goals

- Not a news site or launch-commentary feed.
- Not a redistribution point for copyrighted documents, paywalled papers or proprietary engineering data.
- Not a mirror of third-party repositories; it indexes and, where licenses allow, references them.
- Not a source of operational, safety-critical or flight-certified software.
- Not a claims authority on vehicle performance; performance figures are cited from official user guides, never derived or estimated here.

---

## 2. Scope

### 2.1 In scope

| Domain | Coverage intent |
| --- | --- |
| SpaceX | Company programs, Falcon 9, Falcon Heavy, Starship, Dragon, Starlink — as publicly documented systems, analyzed for engineering and educational purposes. |
| Space agencies | NASA, ESA, JPL and other international agencies: programs, open software, open data, technical report archives. |
| Rocket propulsion | Cycle architectures, engine physics, propellants, nozzle and chamber analysis, ground-test data interpretation. |
| Orbital mechanics & astrodynamics | Two-body and perturbed motion, maneuvers, rendezvous, constellation geometry, conjunction assessment. |
| Satellite engineering | Platforms, payloads, power, thermal, attitude control, ground segment, tracking. |
| Avionics, navigation, telemetry | Flight software architecture concepts, sensor fusion, telemetry pipelines, fault detection. |
| Aerospace software | Open-source ecosystems: orbital libraries, simulation tools, visualization engines, mission-control frameworks. |
| Artificial intelligence | ML/DL for telemetry analytics, anomaly detection, predictive maintenance, vision-based inspection. |
| Big data & distributed systems | Streaming, batch processing, time-series storage for high-rate engineering data. |
| Simulation & digital twins | Flight dynamics, 6-DOF, trajectory design, 3D visualization, digital-twin architectures. |
| Public resources | Datasets, APIs, papers, standards, handbooks — with licensing and provenance. |
| Education | Courses, labs, project briefs, glossary, bilingual study material. |

### 2.2 Out of scope

- Classified, export-controlled or proprietary data (see §14.3).
- Reproduction of copyrighted figures/tables without permission; link and cite instead.
- Real-time operational mission support or conjunction-warning services.
- Hype or speculative performance claims about any vehicle or constellation.

### 2.3 Scope boundary for SpaceX-related material

SpaceX publishes very little source code and no public engineering datasets. Therefore:

- SpaceX content in this repository is **analysis and education based on public documentation** (user guides, mission pages, regulatory filings, published imagery).
- SpaceX vehicles are **referenced**, not reverse-engineered into claimed specifications.
- No numeric performance value may be stated unless it appears in a cited official document.

---

## 3. Information Classification (Mandatory)

Every artifact added to the repository must be assigned exactly one class. The class determines how it may be described, licensed and linked.

| Class | Code | Definition | Repository treatment |
| --- | --- | --- | --- |
| Officially published information | `OFFICIAL` | Published by the operating organization (SpaceX, NASA, ESA, NOAA, etc.) on its own channels. | Summarize + cite URL + capture date. Never relicense. Never imply endorsement. |
| Open-source software | `OSS` | Source code under an OSI-approved or otherwise explicit license that permits reuse. | Reference or vendor only if license permits; record SPDX identifier and obligations. |
| Public technical documentation | `DOCS` | Handbooks, user guides, standards, reports publicly readable but not openly licensed. | Cite and summarize. Do not mirror PDFs unless the license allows redistribution. |
| Public datasets | `DATA` | Machine-readable data published for public use (APIs, catalogs, ephemerides, imagery). | Record provider, access method, update cadence, usage policy, attribution requirement. |
| Community-developed projects | `COMMUNITY` | Third-party projects built by individuals or communities, not the operator. | Label clearly as community; record maintenance status and license. |
| Independent research / original implementation | `ORIGINAL` | Work produced by this repository's contributors. | Owned by this repository; licensed per the repository LICENSE decision (§15 Q1). |

### 3.1 The cardinal rule

> **Publicly accessible ≠ open source.**

A document readable on a website is `OFFICIAL` or `DOCS`, **not** `OSS`. A repository listed on GitHub is `OSS` only if its license file grants reuse rights. If no license is present, the default is **all rights reserved** and the artifact is treated as `DOCS`/`COMMUNITY` reference-only.

### 3.2 Classification examples (as applied in this repository)

| Artifact | Class | License / terms | Why |
| --- | --- | --- | --- |
| `spacex.com` vehicle pages | `OFFICIAL` | Site terms; no reuse license | Company-published marketing/technical pages. |
| Falcon Payload User's Guide (PDF) | `DOCS` | Public PDF, no open license stated | Customer-facing engineering document; cite, do not mirror. |
| `r-spacex/SpaceX-API` | `COMMUNITY` + `OSS` | Apache-2.0 `[VERIFIED: 2026-11-28]` | Community REST API over public launch data. |
| CelesTrak GP data | `DATA` | CelesTrak Usage Policy `[VERIFIED: 2026-11-28]` | Public orbital data with explicit usage constraints. |
| `api.nasa.gov` | `DATA` | NASA API terms + rate limits `[VERIFIED: 2026-11-28]` | Public APIs with key-based quotas. |
| `nasa/openmct` | `OSS` | Apache-2.0 `[VERIFIED: 2026-11-28]` | NASA-developed open-source mission-control framework. |
| `CS-SI/Orekit` | `OSS` | Apache-2.0 `[VERIFIED: 2026-11-28]` | Flight-dynamics library. |
| `openrocket/openrocket` | `OSS` | GPL-3.0-or-later `[VERIFIED: 2026-11-28]` | Model-rocket simulator; copyleft obligations apply. |
| Mission Control project in `09-ENGINEERING-PROJECTS/` | `ORIGINAL` | Repository license (pending, §15 Q1) | Original implementation by this project. |

### 3.3 Attribution requirements

1. Every page and module README ends with a **Sources** section listing class, name, URL and access date.
2. Numbers, figures or tables derived from an external source must cite that source inline, adjacent to the value.
3. Copyleft components (e.g., GPL-3.0 code) must never be statically linked into a differently licensed module without an explicit, documented licensing decision.
4. Where an API requires a key or attribution, both must be documented in the consuming project's README before the code is merged.

---

## 4. Repository Architecture

### 4.1 Top-level map

| Directory | Class of content | Primary purpose | Phase introduced | Current status |
| --- | --- | --- | --- | --- |
| `01-SPACEX/` | `OFFICIAL` + `ORIGINAL` analysis | Public documentation and engineering analysis of SpaceX vehicles, Starlink and operations. | 1 | Scaffolded |
| `02-NASA/` | `OFFICIAL` + `DATA` | NASA programs, open software catalog, public APIs and technical report archives. | 1 | Scaffolded |
| `03-SPACE-ENGINEERING/` | `DOCS` + `ORIGINAL` | Cross-cutting engineering disciplines: propulsion, orbital mechanics, structures, avionics, comms, thermal, safety. | 1 | Scaffolded |
| `04-SATELLITES/` | `DOCS` + `DATA` | Constellations, platforms, ground segment, tracking and orbit determination. | 1–2 | Scaffolded |
| `05-OPEN-SOURCE-SOFTWARE/` | `OSS` | Catalog and evaluation of aerospace open-source projects and tooling. | 1 | Scaffolded |
| `06-ARTIFICIAL-INTELLIGENCE/` | `ORIGINAL` + `OSS` | ML/DL, CV, predictive analytics, anomaly detection, MLOps for aerospace data. | 3 | Scaffolded |
| `07-SIMULATION-AND-MODELING/` | `ORIGINAL` | Flight dynamics, digital twins, 3D visualization, CFD/thermal, mission design. | 4 | Scaffolded |
| `08-DATASETS-AND-APIS/` | `DATA` | Dataset and API registry, ingestion pipelines, licensing and provenance records. | 2 | Scaffolded |
| `09-ENGINEERING-PROJECTS/` | `ORIGINAL` | Five runnable engineering projects (see §7); Project 05 has working code. | 2–5 | Scaffolded; 05 implemented |
| `10-EDUCATION-AND-RESEARCH/` | `ORIGINAL` + `DOCS` | Guides, courses, papers, student projects, bilingual glossary. | 1 | Scaffolded |
| `11-REFERENCES/` | `DOCS` | Curated reference library: vendor guides, agency documents, standards, bibliography. | 1 | Scaffolded |

### 4.2 Directory tree

```text
open-aerospace-engineering/
├── AI_CONTEXT.md                  # This file — foundational context (read first)
├── AGENTS.md                      # Operational rules for AI coding agents
├── ROADMAP.md                     # Phases, milestones, exit criteria
├── ARCHITECTURE.md                # Technical architecture and integration strategy
├── SOURCES.md                     # Verified external resources, licenses, verification log
├── CONTRIBUTING.md                # Contribution workflow and review standards
├── CHANGELOG.md                   # Significant project changes
├── README.md                      # Public entry point (bilingual)
├── .gitignore
│
├── docs/                          # Derived, human-facing documentation — never the source of truth
│   ├── index.html                 # English visual project index (a snapshot of this document)
│   ├── index.es.html              # Spanish mirror of the same snapshot
│   ├── contributions.md           # Contribution-contract ledger: method, counts, status semantics
│   ├── sources/                   # Per-source dossiers expanding SOURCES.md (s6-nasa-github.html, …)
│   └── issues/silent/             # README index + 471 per-repository screening dossiers
│
├── tools/                         # Validation and generation scripts; all run from the repo root
│   ├── check_links.py             # Internal link validation
│   ├── check_tables.py            # Markdown table shape validation
│   ├── export_nasa_repos.py       # GitHub REST → CSV snapshot of the nasa org
│   ├── build_access_db.ps1        # CSV → nasa_github_repositories.accdb
│   ├── scan_contributions.py      # Contribution-contract scan (cached, raw.githubusercontent probes)
│   └── generate_silent_dossiers.py # One dossier per repository classified silent
│
├── db/                            # Generated registry artifacts — git-ignored, regenerable
│   ├── nasa_github_repositories.accdb
│   └── nasa_github_repositories_enriched.csv
│
├── 01-SPACEX/
│   ├── falcon-9/                  # Vehicle overview, stages, reuse, payload integration
│   ├── falcon-heavy/              # Tri-core configuration, performance envelope, missions
│   ├── starship/                  # Super Heavy + Ship, reuse architecture, program milestones
│   ├── dragon/                    # Cargo/Crew Dragon systems, docking, life support
│   ├── starlink/                  # Constellation design, orbital shells, user terminal, laser links
│   └── missions-and-operations/   # Launch campaigns, recovery operations, range and regulatory context
│
├── 02-NASA/
│   ├── programs-and-missions/     # Artemis, SLS, JWST, Mars, Earth observation
│   ├── software-catalog/          # software.nasa.gov entries, release types, usage agreements
│   ├── data-and-apis/             # api.nasa.gov, Earthdata, NTRS access patterns
│   └── technical-reports/         # NTRS-derived summaries and report indexes
│
├── 03-SPACE-ENGINEERING/
│   ├── propulsion/                # Cycles, engines, propellants, nozzle theory, test data interpretation
│   ├── orbital-mechanics/         # Two-body, perturbations, maneuvers, transfers, constellation geometry
│   ├── structures-and-materials/  # Loads, tanks, composites, fatigue, fracture control
│   ├── avionics-and-gnc/          # Flight computers, IMU/GNSS fusion, guidance, control laws
│   ├── communications/            # Link budgets, modulation, ground stations, inter-satellite links
│   ├── thermal-and-fluids/        # Heat transfer, cryogenics, reentry thermal protection
│   └── safety-and-reliability/    # FMEA, fault trees, range safety, human-rating concepts
│
├── 04-SATELLITES/
│   ├── constellations/            # Shell design, phasing, coverage, capacity
│   ├── satellite-platforms/       # Bus subsystems: power, ADCS, propulsion, data handling
│   ├── ground-segment/            # Antennas, modems, telemetry ingest, network topology
│   └── tracking-and-orbits/       # TLE/GP formats, SGP4, ephemerides, conjunction screening
│
├── 05-OPEN-SOURCE-SOFTWARE/
│   ├── catalog/                   # Evaluated projects: purpose, license, maintenance status
│   ├── aerospace-libraries/       # Orekit, poliastro, Skyfield, astropy, SPICE bindings
│   ├── simulation-tools/          # OpenRocket, CesiumJS, Three.js, visualization engines
│   └── tooling-and-devops/        # CI, containers, linting, documentation tooling
│
├── 06-ARTIFICIAL-INTELLIGENCE/
│   ├── machine-learning/          # Classical ML baselines on engineering data
│   ├── deep-learning/             # Sequence models, transformers, physics-informed networks
│   ├── computer-vision/           # Inspection imagery, plume/landing analysis, remote sensing
│   ├── predictive-analytics/      # RUL estimation, degradation modeling, forecasting
│   ├── anomaly-detection/         # Unsupervised/weakly supervised telemetry anomaly detection
│   └── mlops/                     # Experiment tracking, model registry, serving, drift monitoring
│
├── 07-SIMULATION-AND-MODELING/
│   ├── flight-dynamics/           # 3-DOF/6-DOF integrators, atmosphere models, gravity models
│   ├── digital-twins/             # Twin architecture, state estimation, synchronization
│   ├── 3d-visualization/          # Globe rendering, orbit tracks, vehicle state visualization
│   ├── cfd-and-thermal/           # External flow, plumes, thermal margin analysis
│   └── mission-design/            # Delta-v budgets, staging, ascent/entry profiles
│
├── 08-DATASETS-AND-APIS/
│   ├── datasets/                  # Dataset entries with provenance and cadence
│   ├── apis/                      # API registry: endpoints, auth, quotas, rate limits
│   ├── data-engineering/          # Kafka/Spark pipelines, schemas, storage layout
│   └── licensing-and-provenance/  # License matrix, attribution, redistribution rules
│
├── 09-ENGINEERING-PROJECTS/
│   ├── 01-aerospace-mission-control/
│   ├── 02-starlink-constellation-tracker/
│   ├── 03-ai-rocket-telemetry-analyzer/
│   ├── 04-rocket-digital-twin/
│   └── 05-nasa-repository-registry/   # Only project with running code (see §7.5)
│       ├── backend/                   # Spring Boot 3.5 + JdbcTemplate + UCanAccess
│       └── frontend/                  # React 19 + TypeScript + Vite + ECharts
│
├── 10-EDUCATION-AND-RESEARCH/
│   ├── guides/                    # Step-by-step engineering guides
│   ├── courses/                   # Structured curricula and labs
│   ├── research-papers/           # Paper summaries, reproduction notes, original research
│   ├── student-projects/          # Assignment briefs and assessment rubrics
│   └── glossary/                  # Bilingual EN/ES terminology
│
└── 11-REFERENCES/
    ├── spacex/                    # SpaceX user guides and primary documents
    ├── nasa/                      # NASA/NTRS/software catalog references
    ├── esa-and-international/     # ESA, JAXA, ISRO, CNSA, commercial operators
    ├── standards-and-handbooks/   # CCSDS, NASA/SP, ECSS, ISO where publicly available
    └── bibliography/              # Books, papers, canonical texts (citation only)
```

### 4.3 Rationale for the numbering scheme

- **Numeric prefixes** keep the browser and GitHub UI ordering stable and communicating a reading order for newcomers.
- **Two-digit zero padding** avoids sort anomalies past nine entries.
- **Uppercase hyphenated names** are directory-safe across tools and remain readable in URLs.
- **Projects are numbered inside** `09-ENGINEERING-PROJECTS/` so their order reflects roadmap dependency, not importance.

### 4.4 Improvements adopted (and why)

| Change | Rationale | Impact |
| --- | --- | --- |
| Added `01-SPACEX/missions-and-operations/` | Vehicle pages alone cannot host launch cadence, recovery and range/regulatory context without becoming unfocused. | Low risk; pure addition. |
| Renamed `avionics` → `avionics-and-gnc` | Guidance, navigation and control is the discipline that actually consumes avionics data; keeps telemetry and control together. | Terminology clarity. |
| Added `03-SPACE-ENGINEERING/safety-and-reliability/` | Reliability engineering is where anomaly detection and telemetry analytics gain engineering meaning. | Links Phase 3 AI work to domain context. |
| Added `04-SATELLITES/ground-segment/` | Starlink analysis is incomplete without gateways, terminals and network topology. | Required by project 02. |
| Added `08-DATASETS-AND-APIS/licensing-and-provenance/` | The repository's core differentiator is provenance discipline; it needs a home. | Enforces §3. |
| Added `05-OPEN-SOURCE-SOFTWARE/simulation-tools/` | Separates *libraries* (compute) from *simulators/visualizers* (application-level tools). | Prevents a single overloaded catalog. |
| Added `07-SIMULATION-AND-MODELING/mission-design/` | Trajectory/delta-v work is design, not dynamics integration; distinct methods and outputs. | Cleaner ownership of notebooks. |
| Added `11-REFERENCES/bibliography/` | Citation-only records for books/papers that cannot be redistributed. | Legal clarity. |
| Added root context files (`AGENTS.md`, `SOURCES.md`, …) | §11 of the project brief; each owns one concern. | See §12 for non-duplication rules. |

**Explicitly rejected changes** (documented to prevent re-litigation):

| Rejected | Reason |
| --- | --- |
| Collapsing all 11 top-level directories into `docs/` | Destroys the classification separation that §3 depends on. |
| Adding a `12-MILITARY/` or defense-analysis directory | Outside the educational/open scope; export-control and ethical risk. |
| Renaming `01-SPACEX` to a neutral name | Camouflages the subject rather than clarifying it; disclaimers in §14 handle the affiliation risk. |
| Storing PDFs of vendor guides inside `11-REFERENCES/` | Most vendor guides carry no redistribution license. Store metadata + link instead. |
| One `projects/` monorepo for all code | The four projects use different stacks and runtimes; a monorepo would couple their release cycles. |

### 4.5 Naming conventions

| Element | Convention | Example |
| --- | --- | --- |
| Top-level directory | `NN-UPPER-KEBAB-CASE` | `07-SIMULATION-AND-MODELING` |
| Subdirectory | `lower-kebab-case` | `anomaly-detection` |
| Project directory | `NN-lower-kebab-case` | `03-ai-rocket-telemetry-analyzer` |
| Markdown file | `UPPER_SNAKE_CASE.md` for governance docs, `lower-kebab-case.md` for content | `AI_CONTEXT.md`, `glossary/terms.md` |
| Code file | Language convention (`snake_case.py`, `PascalCase.java`, `kebab-case.tsx`) | `telemetry_ingest.py` |
| Dataset snapshot | `provider-dataset-YYYYMMDD.csv` | `celestrak-starlink-20261128.csv` |
| ADR | `docs/adr/NNNN-title.md` (created in Phase 2) | `0001-use-postgresql-timescaledb.md` |

### 4.6 Status vocabulary for content

Each content README should open with a status block:

```markdown
> Status: scaffold | draft | reviewed | stable | deprecated
> Class: OFFICIAL | OSS | DOCS | DATA | COMMUNITY | ORIGINAL
> Verified: YYYY-MM-DD (or "n/a" for proposals)
> Owner: <area or person>
```

---

## 5. Technology Stack

### 5.1 Decision status legend

`ADOPTED` — committed for the referenced project; `CANDIDATE` — allowed and preferred but not yet exercised; `EVALUATE` — under comparison, no commitment; `DEFERRED` — consciously postponed.

### 5.2 Backend

| Technology | Status | Role in this repository | Aerospace application |
| --- | --- | --- | --- |
| **Java 17+** | ADOPTED | Primary language for mission-control services; records, sealed types and pattern matching make telemetry domain models explicit. LTS baseline keeps CI reproducible. | Flight-data services, ground-segment APIs, high-throughput ingestion with backpressure. |
| **Spring Boot** | ADOPTED | Service framework for Mission Control (`09-…/01-aerospace-mission-control`): REST, validation, actuator metrics, security. | Mission operations back end, telemetry query APIs, alerting services. |
| **Python 3.11+** | ADOPTED | Analysis, simulation, ML and data engineering lingua franca. | Orbital propagation, telemetry analytics, model training, notebook-based research. |
| **FastAPI** | ADOPTED | Lightweight API layer for Python services and models (Pydantic schemas double as documentation). | Model-serving endpoints, propagation services, dataset query APIs. |

**Interoperability contract:** Java services expose JSON over HTTP (OpenAPI 3.1); Python services expose the same; the shared domain schema lives in `08-DATASETS-AND-APIS/data-engineering/` and is versioned. Schemas are the integration boundary — not shared code.

### 5.3 Frontend

| Technology | Status | Role | Aerospace application |
| --- | --- | --- | --- |
| **React** | ADOPTED | Primary UI library for dashboards and the tracker. | Mission dashboards, telemetry plots, alert consoles. |
| **Angular** | CANDIDATE | Alternative for form-heavy, enterprise-style consoles; documented so the choice stays reversible. | Ground-segment operations consoles where strict structure helps. |
| **TypeScript** | ADOPTED | Type safety for all frontend code; required for shared API types. | Typed telemetry events, orbital state vectors, unit-safe quantities. |
| **JavaScript** | ADOPTED (limited) | Only for prototypes, notebooks-adjacent demos and build tooling. | Quick visual experiments. |
| **Three.js** | ADOPTED | WebGL rendering for vehicle models, trajectory ribbons and 3D digital-twin views. | Rocket Digital Twin, Starlink tracker 3D mode. |
| **Vite** | ADOPTED | Dev server and build; `tsc --noEmit` is the type gate. | Every frontend. |
| **ECharts** | ADOPTED | Analytical charting where a chart must carry axes, log scales and tooltips. | Statistics tab of Project 05; telemetry overlays later. |

**Rule:** no frontend ships without TypeScript types derived from the service's OpenAPI schema. Numeric domains (angles, rates, units) are encoded in the type layer, not in comments.

> **Known deviation.** Project 05 has no OpenAPI document; `frontend/src/types.ts` is maintained by hand against the controller and drifts silently when a field is added. The backend was updated with `contribution_status`, `recent_days` and `guide_source` without a contract test catching a mismatch — it was caught by reading the code. Treat hand-written `types.ts` as debt: adding a field means updating three places (record, controller signature, TypeScript type) with nothing enforcing the link.

### 5.3.1 Frontend conventions established in Project 05

These are operational rules distilled from real defects, not preferences. A new dashboard should follow them.

| Concern | Rule | Origin |
| --- | --- | --- |
| **Chart bundle** | Import ECharts lazily, per page, not at app root. The registry table must never pay for the chart bundle. | Loading ECharts eagerly made the table tab wait on a ~1 MB bundle it never used. |
| **Colour assignment** | Never hash a label to a colour. Register values in sorted order and assign stable slots; give each slot a distinct tone. | Hashing produced collisions — OCaml and TypeScript rendered identically, others were indistinguishable. |
| **Chip palettes** | Language and licence chips are separate palettes with their own tone ladders; status chips are a fixed semantic set (see §7.5). | Reusing one palette made a licence look like a language. |
| **KPI scoping** | Every figure in a KPI strip must describe the same population, and the label must say which one. A page-scoped count beside window-scoped counts is a defect even when each number is correct. | The Recent tab showed "4 open" (visible page) next to "209 repositories" (whole window). |
| **Table alignment** | Text identifiers (repository, name, description) are left-aligned; all categorical and numeric columns are centred. | Mixed alignment made the eye rescan every row. |
| **Column width** | Full-width text where the column is the widest — do not cap a description at a "readable" `ch` width when the cell already has room. | Two rounds of narrowing and re-widening; the cap was the wrong instinct. |
| **Tab navigation** | Tabs are component state, not routes, until a deep link is actually required. | Avoids a router dependency for three views. |
| **Empty and error states** | Every fetch renders three states: loading, error with the message, and empty. No spinner-only or blank-on-failure paths. | A missing backend field produced a blank white page instead of an error. |

### 5.4 Artificial Intelligence

| Technology | Status | Role | Aerospace application |
| --- | --- | --- | --- |
| **PyTorch** | ADOPTED | Primary DL framework; dynamic graphs suit variable-length telemetry windows. | Sequence models for telemetry, physics-informed networks, autoencoders. |
| **TensorFlow** | CANDIDATE | Secondary; used when a published model or TF-only tool must be reproduced. | Reproducing external research artifacts. |
| **Hugging Face** | ADOPTED | Model/dataset hub, tokenizers, `transformers`, `datasets`, experiment hygiene. | Time-series transformers, embedding-based anomaly scoring, dataset versioning. |
| **Machine Learning (classical)** | ADOPTED | Baselines first: regression, trees, clustering, PCA. | Sensor calibration, drift detection, channel correlation. |
| **Deep Learning** | ADOPTED | Sequence and spatial models where baselines are insufficient. | Telemetry reconstruction, anomaly localization. |
| **Computer Vision** | CANDIDATE | Inspection and remote-sensing imagery. | Plume/landing imagery analysis, structure inspection, satellite imagery. |
| **Predictive Analytics** | ADOPTED | Remaining-useful-life and degradation forecasting. | Engine health trending, battery degradation, valve drift. |
| **Anomaly Detection** | ADOPTED | Core research thread; must be evaluated with engineering-relevant metrics, not accuracy alone. | Multivariate telemetry anomaly detection, changepoint detection. |

**Non-negotiable ML rules:** baseline before deep model; time-based splits only (never random splits on time series); no target leakage through future windows; every experiment records dataset hash, seed, and metric definition; reported metrics include false-alarm rate at a stated operating threshold.

### 5.5 Data engineering

| Technology | Status | Role | Aerospace application |
| --- | --- | --- | --- |
| **Apache Kafka** | ADOPTED | Event backbone: telemetry frames, orbital state updates, alert events. Topics keyed by vehicle/satellite id for ordering. | Real-time telemetry streaming, tracker update fan-out. |
| **Apache Spark** | CANDIDATE (Phase 2+) | Batch/structured streaming for historical replays and feature backfills. | Mission replay analytics, large-scale feature generation. |
| **Big Data processing** | ADOPTED (concept) | Partitioning by time and vehicle; columnar storage for telemetry history; retention policy per dataset. | Multi-year telemetry archives. |
| **Distributed systems** | ADOPTED (concept) | Idempotent consumers, at-least-once delivery with deduplication keys, replayable topics. | Ground-segment style reliability without over-engineering. |

### 5.6 Databases

| Technology | Status | Role | Why this store |
| --- | --- | --- | --- |
| **PostgreSQL** | ADOPTED | System of record: missions, vehicles, satellites, users, alert rules, provenance records. | Strong relational integrity for engineering metadata. |
| **TimescaleDB** | ADOPTED | Time-series hypertables for telemetry and orbital states (PostgreSQL extension). | SQL + time bucketing + compression without a second query language. |
| **MongoDB** | CANDIDATE | Document store for heterogeneous payloads: raw API responses, document metadata, model cards. | Schema-flexible snapshots of external sources. |
| **MS Access (`.accdb`)** | ADOPTED (registry only) | Local, single-file registry for the 636-repository NASA inventory: one table, sixteen columns, no server. Read through UCanAccess JDBC. | Not an aerospace store — a convenience for a desktop-owned dataset small enough for one file. |
| **SQLite / CSV** | ADOPTED (interchange) | The enriched CSV is the portable form of the Access table; every analysis script reads it rather than opening the database. | Lets Python tooling work without a Windows COM or JDBC dependency. |

**Rule:** exactly one system of record per entity. Time-series data lives in TimescaleDB; raw external snapshots live in object storage or MongoDB; PostgreSQL holds referential metadata. No dual writes without a documented consistency strategy.

**Access-specific rules** (each learned from a failure, see §7.5):

- Access has **no dependable Hibernate dialect** — use `JdbcTemplate`, not JPA.
- Access SQL has **no `LIMIT/OFFSET`** — paging is applied in the service layer, after the query.
- Supply the `DataSource` **explicitly**. An ambient `SPRING_DATASOURCE_URL` in the environment silently redirected the app to an unrelated MySQL instance while every log line looked healthy.
- `AllowZeroLength` is a **text-only** property; applying it to numeric or Boolean fields fails at creation time.
- A field's description can only be set **after** the field is appended to the table.
- Name every table and column in **lower_case_with_underscores**, matching the CSV, so no layer has to translate.
- The `.accdb` and the CSV are **git-ignored regenerable artifacts**, never committed.

### 5.7 Cloud

| Provider | Status | Intended use |
| --- | --- | --- |
| **AWS** | ADOPTED (primary reference) | S3 for raw snapshots, managed Kafka (MSK), container runtime, batch jobs. |
| **Microsoft Azure** | CANDIDATE | Equivalent mapping documented for portability (Blob Storage, Event Hubs, AKS). |
| **Google Cloud Platform** | CANDIDATE | BigQuery/Dataflow mapping for analytics-heavy experiments. |

**Portability rule:** every cloud-specific service must have a documented local/self-hosted substitute (Docker Compose) so the repository remains runnable without a cloud account. Storage uses an S3-compatible abstraction (`boto3` + MinIO locally).

### 5.8 Aerospace simulation

| Technology | Status | Role | Notes |
| --- | --- | --- | --- |
| **Python** | ADOPTED | Glue, analysis, propagation orchestration, plotting, ML. | NumPy/SciPy/Pandas as the numeric base. |
| **C++** | CANDIDATE | Performance-critical integrators and physics kernels exposed to Python. | Only when profiling proves the need. |
| **OpenRocket** | ADOPTED (education) | Model-rocket aerodynamics/stability simulation; GPL-3.0-or-later `[VERIFIED: 2026-11-28]`. | Used as a reference tool; not embedded in proprietary code paths. |
| **Orekit** | ADOPTED | High-fidelity flight dynamics: frames, time scales, perturbations, orbit determination; Apache-2.0 `[VERIFIED: 2026-11-28]`. | Java library; consumed by Mission Control and cross-checked from Python. |
| **CesiumJS** | CANDIDATE | Geospatial globe rendering with time-dynamic entities; Apache-2.0 `[VERIFIED: 2026-11-28]`. | Alternative to Three.js when accurate globe/terrain is required. |
| **Three.js** | ADOPTED | Custom 3D scenes and vehicle models; MIT `[VERIFIED: 2026-11-28]`. | Digital twin visualization. |

**Fidelity rule:** any simulated value stored in the database must carry `model_id`, `model_version`, and `assumptions` metadata. Simulation outputs are never merged into `DATA`-class tables.

### 5.9 Supporting stack (tooling)

| Layer | Choice | Status |
| --- | --- | --- |
| Containers | Docker + Docker Compose (local), Kubernetes (phase 5) | ADOPTED |
| Python env | `uv` or `pip` + lockfile; one virtualenv per project | ADOPTED |
| Java build | Maven or Gradle per project, wrapper committed | ADOPTED |
| Frontend build | Vite | ADOPTED |
| Lint/format | Ruff + Black (Python), ESLint + Prettier (TS), Spotless (Java) | ADOPTED |
| Tests | pytest, JUnit 5, Vitest/Playwright | ADOPTED |
| CI | GitHub Actions (lint, tests, link check, license check) | ADOPTED |
| Docs | Markdown + Mermaid; optional MkDocs site in Phase 5 | ADOPTED / DEFERRED |

---

## 6. Reference Sources

The authoritative, per-source verification record lives in [`SOURCES.md`](SOURCES.md). This section is the engineering summary.

### 6.1 Verified primary sources

All entries below returned HTTP 200 on **2026-11-28** unless noted.

| # | Name | Class | URL | Technical relevance | Documentation available | License / terms | Status |
| --- | --- | --- | --- | --- | --- | --- | --- |
| S1 | SpaceX corporate site | `OFFICIAL` | <https://www.spacex.com/> | Vehicle families, mission pages, program narrative. | Web pages, mission updates. | Site terms; no reuse license. | `[VERIFIED: 2026-11-28]` |
| S2 | Starlink | `OFFICIAL` | <https://www.starlink.com/> | Service architecture, coverage, terminal products, latency claims. | Product/support pages, coverage map. | Site terms. | `[VERIFIED: 2026-11-28]` |
| S3 | SpaceX on GitHub (`github.com/SpaceX`) | `COMMUNITY` — **NOT SpaceX** | <https://github.com/SpaceX> | **Do not cite as a SpaceX source.** Verified to be a personal user account with 26 unrelated repositories (Minecraft, pfSense docs, CentOS kernels). | n/a | Mixed per repo. | `[VERIFIED: 2026-11-28]` — reclassified |
| S4 | Falcon Payload User's Guide (PDF) | `DOCS` | <https://content.spacex.com/cms-assets/assets/falcon-users-guide-2025-05-09.pdf> | Authoritative public source for Falcon 9/Falcon Heavy interfaces, environments, payload accommodations. | Full PDF (2025-05-09 edition). | Public PDF; no redistribution license stated — cite, do not mirror. | `[VERIFIED: 2026-11-28]` |
| S5 | Rideshare Payload User's Guide (PDF) | `DOCS` | <https://storage.googleapis.com/rideshare-static/Rideshare_Payload_Users_Guide.pdf> | Smallsat rideshare interfaces, plate configurations, mission integration. | Full PDF; linked from <https://www.spacex.com/rideshare>. | Public PDF; cite, do not mirror. | `[VERIFIED: 2026-11-28]` |
| S6 | NASA on GitHub | `OSS` (varies) | <https://github.com/nasa> | 636 public repositories `[VERIFIED: 2026-11-28]`; broad spread of flight software, tools, data clients. | Per-repository READMEs and licenses. | **Varies per repository** — never assume; check each `LICENSE`. | `[VERIFIED: 2026-11-28]` |
| S7 | NASA Software Catalog | `OFFICIAL` | <https://software.nasa.gov/> | Hundreds of NASA codes with release types and usage agreements; entry point for legal, no-cost access. | Catalog entries, FAQs, downloadable catalog PDF. | Release types: General Public, Open Source, U.S. Release Only, U.S. and Foreign, U.S. Government Purpose. Not all are open source. | `[VERIFIED: 2026-11-28]` |
| S8 | NASA Technical Reports Server (NTRS) | `DOCS` | <https://ntrs.nasa.gov/> | Primary archive for aerospace technical reports, conference papers, theses. | Search + full-text where public. | Public reading; redistribution varies per document. | `[VERIFIED: 2026-11-28]` |
| S9 | NASA Open APIs | `DATA` | <https://api.nasa.gov/> | Key-based APIs (NeoWs, DONKI, EPIC, GIBS, imagery). | Interactive docs, example queries, response samples. | API terms; key required for sustained use. Rate limits: 1,000 req/hour per key; `DEMO_KEY` 30/hour and 50/day per IP. | `[VERIFIED: 2026-11-28]` |
| S10 | CelesTrak | `DATA` | <https://celestrak.org/> | GP/SupGP element sets, SATCAT, SOCRATES conjunction data, EOP and space-weather files. | Format docs, tutorials, usage policy. | CelesTrak Usage Policy (2026-05-15, updated 2026-11-16) — behavioral and rate constraints. | `[VERIFIED: 2026-11-28]` |
| S11 | SpaceX-API (community) | `COMMUNITY` + `OSS` | <https://github.com/r-spacex/SpaceX-API> | REST API for launches, rockets, cores, capsules, Starlink, launchpads, landing pads. | OpenAPI docs, client list. | Apache-2.0 `[VERIFIED: 2026-11-28]`; ~10.9k stars; last push 2024-08-17. | `[VERIFIED: 2026-11-28]` |
| S12 | European Space Agency | `OFFICIAL` | <https://www.esa.int/> | Missions, launchers, science, Earth observation; ESA open data and software portals. | Mission pages, publications. | Site terms; separate licenses for ESA open-source/data products. | `[VERIFIED: 2026-11-28]` |
| S13 | NASA/JPL | `OFFICIAL` | <https://www.jpl.nasa.gov/> | Deep-space missions, robotics, deep-space network, asteroid watch. | Mission pages, news, datasets via linked portals. | Site terms. | `[VERIFIED: 2026-11-28]` (GET 200; HEAD returns 403 to non-browser clients) |

### 6.2 Supporting open-source components (verified licenses)

| Component | URL | License | Verification |
| --- | --- | --- | --- |
| Orekit | <https://github.com/CS-SI/Orekit> | Apache-2.0 | `[VERIFIED: 2026-11-28]`; actively maintained |
| OpenRocket | <https://github.com/openrocket/openrocket> | GPL-3.0-or-later (per `LICENSE.TXT`; GitHub reports "Other") | `[VERIFIED: 2026-11-28]` |
| NASA Open MCT | <https://github.com/nasa/openmct> | Apache-2.0 (per `LICENSE.md`; GitHub reports "NOASSERTION") | `[VERIFIED: 2026-11-28]` |
| CesiumJS | <https://github.com/CesiumGS/cesium> | Apache-2.0 | `[VERIFIED: 2026-11-28]` |
| Three.js | <https://github.com/mrdoob/three.js> | MIT | `[VERIFIED: 2026-11-28]` |
| Astropy | <https://github.com/astropy/astropy> | BSD-3-Clause | `[VERIFIED: 2026-11-28]` |
| Skyfield | <https://github.com/skyfielders/python-skyfield> | MIT | `[VERIFIED: 2026-11-28]` |
| poliastro | <https://github.com/poliastro/poliastro> | MIT | `[VERIFIED: 2026-11-28]`; **low recent activity (last push 2023-10-14)** — treat as reference, not a dependency |

### 6.3 Corrections to previously assumed sources

| Assumption | Verified reality | Action |
| --- | --- | --- |
| `github.com/SpaceX` hosts SpaceX software | Personal account ("Michael Williams"), created 2010, 26 unrelated repos. | Removed from official list; retained only as a cautionary example. No SpaceX official GitHub organization was verified. SpaceX-related code sources in this repository are therefore `COMMUNITY` (SpaceX-API) or `ORIGINAL`. |
| CelesTrak TLE is the default format | TLE cannot carry the new 6-digit catalog numbers; 5-digit numbers were exhausted on **2026-07-11**. | All tooling must use CelesTrak CSV/JSON GP formats; TLE only for legacy objects, and never as the storage schema. |
| NASA APIs are a single stable surface | APOD migrated to a WordPress endpoint on **2026-09-10** (legacy archived 2026-12-01); Earth API archived in favor of Earthdata GIBS; Mars Rover API archived. | API consumers must not hard-code legacy endpoints; see `08-DATASETS-AND-APIS/apis/`. |

### 6.4 Source acquisition rules

1. Prefer first-party, operator-published sources over aggregators.
2. Record `access date`, HTTP status and final URL (after redirects) in [`SOURCES.md`](SOURCES.md).
3. Never mirror a PDF unless its license explicitly permits redistribution; store metadata + URL instead.
4. Never scrape at a rate that violates a published usage policy (CelesTrak is explicit about HTTP 403/301/404 handling).
5. If a source changes, add a dated correction entry rather than silently editing history.

---

## 7. Engineering Projects

Five independent, original projects. They share conventions and some infrastructure, but **none of them is an official SpaceX, NASA or ESA system**.

Shared characteristics:

- Each project is self-contained under `09-ENGINEERING-PROJECTS/NN-name/` with its own README, run instructions and tests.
- Each project must be runnable locally via Docker Compose without cloud credentials (mock/synthetic data when a live source needs a key).
- Each project declares its data sources and their class (`OFFICIAL`, `DATA`, `COMMUNITY`, `ORIGINAL`).
- Each project's detailed specification lives in its own README to avoid duplicating context here.

### 7.1 Project 01 — Aerospace Mission Control

| Aspect | Definition |
| --- | --- |
| **Purpose** | Mission monitoring and analytics platform: ingest simulated or recorded telemetry, evaluate alert rules, visualize mission state, and produce post-mission analytics. Teaches ground-segment architecture end to end. |
| **Architecture** | Producer → Kafka topic (`telemetry.raw`) → Spring Boot ingest service (validation, unit normalization, enrichment) → TimescaleDB → query/alert services (REST, SSE) → React dashboard. Alert engine evaluates declarative rules and publishes to `alerts.events`. |
| **Technologies** | Java 17+, Spring Boot 3.x, Kafka, PostgreSQL + TimescaleDB, React + TypeScript, Docker Compose, JUnit 5, Testcontainers. |
| **Data sources** | `ORIGINAL` synthetic telemetry generator (default); optional replay of public launch webcast telemetry transcribed by contributors (must be labeled). No proprietary telemetry. |
| **Core functional requirements** | FR-1 stream ingest at ≥1 kHz aggregate with ordering per vehicle; FR-2 schema-validated frames with explicit units; FR-3 time-bucketed queries (1s/10s/1m) with downsampling; FR-4 rule engine with threshold, rate-of-change and persistence operators; FR-5 alert lifecycle (open/ack/resolve) with audit trail; FR-6 live dashboard with 10 Hz UI refresh; FR-7 mission replay from stored windows; FR-8 provenance metadata per stream. |
| **Directory structure** | `backend/` (Spring Boot modules: `ingest`, `query`, `alerts`, `common`), `frontend/` (React app), `infra/` (docker-compose, DB migrations), `simulator/` (telemetry generator), `docs/` (architecture, API, runbook). |
| **Roadmap** | M1 schema + generator → M2 ingest + storage → M3 query API → M4 dashboard → M5 alert engine → M6 replay + hardening. |
| **Testing** | Unit tests for normalization and rule evaluation; Testcontainers integration tests for Kafka/Postgres; contract tests against OpenAPI; load test at target ingest rate; deterministic replay test asserting identical alert sequences. |
| **Documentation** | Architecture diagram, OpenAPI spec, telemetry schema reference, alert-rule DSL reference, operations runbook, ADRs for storage and messaging choices. |

### 7.2 Project 02 — Starlink Constellation Tracker

| Aspect | Definition |
| --- | --- |
| **Purpose** | Satellite visualization and orbital tracking application: acquire public orbital element sets, propagate positions, render the constellation in 3D/2D, and answer engineering questions about shell geometry, coverage and passes. |
| **Architecture** | Ingestion job (CelesTrak GP CSV) → normalization to an internal state-vector/element model → propagation service (SGP4 via a Python library, cross-checked against Orekit) → FastAPI (positions, ground tracks, passes) → React + Three.js/CesiumJS client with time control. Optional TimescaleDB cache of propagated states for replay. |
| **Technologies** | Python 3.11+, FastAPI, NumPy, `sgp4`-class propagation, Skyfield (candidate), Three.js (adopted), CesiumJS (candidate), PostgreSQL/TimescaleDB (optional), React + TypeScript. |
| **Data sources** | CelesTrak GP/SupGP (class `DATA`, subject to the CelesTrak Usage Policy); SATCAT for object metadata. Must honor: CSV over JSON, one download per update cycle (2 h for GP), gzip/brotli, stop on non-200 responses. |
| **Core functional requirements** | FR-1 configurable constellation filter (e.g., by group/name); FR-2 propagation with documented epoch handling and frame definitions; FR-3 3D globe with orbit tracks and ground tracks; FR-4 observer pass prediction (rise/culmination/set) with elevation mask; FR-5 shell/altitude/inclination analytics; FR-6 time scrubbing with cached propagation; FR-7 explicit data-freshness indicator per object. |
| **Directory structure** | `ingest/` (fetch, validate, store raw), `propagation/` (SGP4 wrapper, frames, time scales), `api/` (FastAPI), `web/` (React + 3D), `data/` (schemas, cached snapshots — never committed if large), `docs/`. |
| **Roadmap** | M1 ingest + freshness tracking → M2 propagation + tests against known vectors → M3 API → M4 2D/3D visualization → M5 pass prediction → M6 analytics + performance. |
| **Testing** | Propagation validated against published test vectors and against an independent implementation; tolerance-based numeric tests; ingestion tests against recorded fixtures (no live calls in CI); snapshot tests for API schemas; performance test for ≥5,000 objects at interactive frame rates. |
| **Documentation** | Data-source compliance note (CelesTrak policy), coordinate/time convention reference (TEME → ECEF → geodetic), propagation accuracy statement, API reference, visualization guide. |

### 7.3 Project 03 — AI Rocket Telemetry Analyzer

| Aspect | Definition |
| --- | --- |
| **Purpose** | AI-based telemetry analytics for anomaly detection, predictive analysis and engineering visualization. Demonstrates a defensible ML workflow on high-rate multivariate sensor data. |
| **Architecture** | Offline: dataset builder → feature pipeline (windowing, normalization) → baseline models → deep models → evaluation → model registry. Online: FastAPI inference service consuming Kafka `telemetry.raw` → anomaly scores to `telemetry.scores` → dashboard overlay. |
| **Technologies** | Python, PyTorch, scikit-learn, Hugging Face (`datasets`, `transformers` where justified), FastAPI, Kafka, TimescaleDB, React dashboard, MLflow-compatible tracking (candidate). |
| **Data sources** | `ORIGINAL` synthetic telemetry with injected fault modes (default, reproducible seeds); optional public launch telemetry transcriptions; any external dataset must be `DATA`-class with recorded license. |
| **Core functional requirements** | FR-1 reproducible dataset generation with labeled fault injection; FR-2 baseline models (PCA residual, isolation forest, per-channel thresholds); FR-3 deep model (autoencoder or sequence model) with the same evaluation harness; FR-4 detection metrics at a stated false-alarm budget (precision/recall, detection delay, time-to-detect); FR-5 explainability output (channel attribution per alert); FR-6 online scoring with latency budget; FR-7 model cards and dataset cards. |
| **Directory structure** | `data/` (generators, schemas), `features/`, `models/` (baselines, deep, registry), `evaluation/` (metrics, reports), `serving/` (FastAPI), `dashboard/`, `docs/`. |
| **Roadmap** | M1 synthetic dataset + fault taxonomy → M2 baselines + evaluation harness → M3 deep model → M4 explainability → M5 online serving → M6 drift and retraining study. |
| **Testing** | Unit tests for feature/windowing logic (leakage guards); determinism tests (same seed → same metrics); metric regression thresholds in CI on a fixed evaluation set; serving contract tests; integration test proving an injected fault is detected end to end. |
| **Documentation** | Problem framing, fault taxonomy, metric definitions with justification, model cards, dataset cards, reproduction instructions, limitations statement (synthetic ≠ flight). |

### 7.4 Project 04 — Rocket Digital Twin

| Aspect | Definition |
| --- | --- |
| **Purpose** | 3D simulation environment combining physics, trajectories, modeling and engineering visualization: a twin that mirrors vehicle state, propagates dynamics and renders the result with engineering overlays. |
| **Architecture** | Physics core (6-DOF or staged 3-DOF integrator, atmosphere and gravity models) → state bus (Kafka or in-process for single-user mode) → twin service (state estimation, history, derived quantities) → WebSocket/SSE → Three.js scene with telemetry overlays. |
| **Technologies** | Python (NumPy/SciPy) physics core; optional C++ kernel for hot loops; Three.js + React + TypeScript front end; CesiumJS optional for globe-accurate views; Orekit for cross-validation of orbital phases. |
| **Data sources** | `ORIGINAL` vehicle model definitions (mass/stage/thrust profiles sourced from public user guides where cited, else declared synthetic); no proprietary geometry. Models are simplified, non-flight-representative. |
| **Core functional requirements** | FR-1 configurable vehicle model (stages, mass, propellant, thrust curve as parameters, not hard-coded constants); FR-2 integrator with selectable step control and documented error; FR-3 ascent trajectory to orbit insertion with event detection (MECO, staging, fairing, SECO); FR-4 telemetry-like outputs (altitude, velocity, acceleration, attitude, dynamic pressure); FR-5 3D replay with timeline scrubbing; FR-6 engineering overlays (thrust/mass/dynamic-pressure plots synchronized to 3D); FR-7 twin state divergence indicator when fed external telemetry. |
| **Directory structure** | `physics/` (integrator, models, events), `twin/` (state bus, estimation), `web/` (Three.js scene, UI), `assets/` (models, textures with license), `docs/` (physics assumptions). |
| **Roadmap** | M1 vehicle model + 1D ascent → M2 event detection + energy checks → M3 3D scene → M4 replay + overlays → M5 twin synchronization → M6 sensitivity/validation study. |
| **Testing** | Energy and momentum conservation checks; comparison against published analytical cases (e.g., vacuum ballistic) with tolerance; regression tests on trajectory fixtures; determinism tests; numeric property tests (monotonic altitude during ascent phase); visual acceptance checklist. |
| **Documentation** | Model assumptions and validity regime, equation set with references, parameters table with provenance, tolerance rationale, "not for flight" disclaimer, user guide for the 3D environment. |

### 7.5 Project 05 — NASA Repository Registry

**Status: implemented and running.** The only project in this repository with code. It is a read-only analytical front end over a captured dataset, not a service with write paths.

| Aspect | Definition |
| --- | --- |
| **Purpose** | Make the MS Access registry of the 636 public `nasa` repositories queryable from a browser: search, filter by language/licence/age, sort, paginate — and answer the questions the inventory was built to answer (what is licensed, what is alive, what accepts contributions). |
| **Architecture** | Access `.accdb` → UCanAccess JDBC → Spring Boot (`JdbcTemplate`, explicit `DataSource`) → typed JSON → React. Filtering happens in SQL; paging and the recency window happen in the service, because Access SQL has no `LIMIT/OFFSET` and age is stored as magnitude + unit rather than as a date. |
| **Technologies** | Java 21, Spring Boot 3.5, Spring JDBC, UCanAccess 5.3, React 19, TypeScript, Vite, ECharts 6. |
| **Data sources** | `db/nasa_github_repositories.accdb`, generated from the GitHub REST API (`DATA`, register entry S6) by `tools/export_nasa_repos.py` + `tools/build_access_db.ps1`; contribution fields added by `tools/scan_contributions.py`. Snapshot instant recorded in `captured_on` — all age arithmetic is relative to it, never to wall-clock now. |
| **Endpoints** | `GET /api/repositories` (filters `q`, `language`, `license`, `age_unit`, `contribution_status`, `recent_days`, `sort`, `dir`, `page`, `size`), `GET /api/filters`, `GET /api/stats`, `GET /api/analytics`, plus a styled HTML landing page at `/`. |
| **Core functional requirements** | FR-1 filter by free text, language, licence, age unit and contribution status; FR-2 whitelisted sort keys; FR-3 pagination with total count; FR-4 distinct-value endpoints driving the filters; FR-5 aggregate stats including missing-licence counts; FR-6 explicit failure when the database file is absent; FR-7 a statistics view of **27 charts and 5 consolidated tables** from one `/api/analytics` payload; FR-8 a contribution-contract analysis with a language cross-tab; FR-9 recency views over the capture. |
| **Tabs** | **Registry** — 636 rows, 50 per page, click-to-sort, chips for language/licence/contribution, status legend beneath the table. **Recent (4 months)** — 209 repositories pushed within 122 days of the snapshot, newest first. **Statistics** — 27 ECharts charts, 5 cross-tab tables, lazy-loaded bundle. |
| **Directory structure** | `backend/` (`config/`, `domain/`, `repository/`, `service/`, `web/`), `frontend/` (`pages/`, `components/`, `charts/`, `api.ts`, `types.ts`, `palette.ts`), `README.md` owning the endpoint table and verification log. |
| **Testing** | `Probe.java` standalone JDBC probe; endpoint checks via HTTP; browser verification of filtering, sorting, paging, KPI values and chart counts. There is **no automated test suite and no CI** — every verification in this project has so far been manual and recorded in the README. |
| **Known debt** | Hand-written `types.ts` (§5.3); paging is offset-based over 636 rows, which is fine at this size and wrong at 10⁵; the analytics service recomputes every aggregate per request instead of caching; no OpenAPI document, so no contract test. |
| **Roadmap** | Add `Reviewed`/`Notes` columns with a PATCH endpoint so the registry doubles as the review log for the source dossiers; add an automated test suite once a second consumer exists; keep paging offset-based while the dataset is fixed. |
| **Documentation** | Project README (endpoint table, verification log, Recent-tab rationale), the dataset record in `08-DATASETS-AND-APIS/datasets/nasa-repositories.md`, the contribution ledger `docs/contributions.md`, and this entry. |

#### 7.5.1 The contribution-status model (interpretation rules)

The scan answers one narrow, mechanical question: *does this repository publish contribution guidance, and is its issue tracker open?* Nothing more. The six labels are derived as follows and must never be quoted as a judgement of intent.

| Status | Derivation | Count | Meaning — and what it does **not** mean |
| --- | --- | --- | --- |
| `open` | guide **and** code of conduct **and** issues enabled | 14 | Documented route plus community norms. |
| `documented` | guide **and** issues enabled, no code of conduct | 135 | Documented route, no conduct policy. |
| `silent` | **no guide found**, issues enabled | 471 | No contribution instructions in the locations inspected. **Not** proof that maintainers refuse contributions, that the project is abandoned, or that a policy is breached. |
| `gated` | guide present, **issues disabled** | 3 | A route is documented but the tracker is closed — contact must go through the documented channel. |
| `closed` | no guide **and** issues disabled | 13 | No public route found at all. |
| `unscanned` | scan has not run for this row | 0 | Unknown, by construction. |

Locations inspected: `CONTRIBUTING.md`, `CODE_OF_CONDUCT.md`, `GOVERNANCE.md`, the issue-tracker flag, and — after a correction — `README.md` as a fallback. The fallback matters: 42 repositories carried contribution instructions only in their README and were misclassified `silent` by the first pass, so a guide in `README.md` is recorded as `guide_source = README.md`, not discarded.

**Permanent rules for anyone extending this analysis:**

1. **`silent` is this project's screening label, not a status the repository claims.** Say "classified silent by our scan", never "is a silent repository".
2. **Never file issues in bulk.** 471 dossiers exist to prevent that: most recommend *no contact*, because a dormant project does not need a contribution guide.
3. **Licence before process.** For an active repository with no licence, the missing licence is the substantive issue; a `CONTRIBUTING.md` request is secondary.
4. **Do not describe GitHub's "Other" as permissive.** It is unclassified. 226 repositories sit there, 261 more report no licence at all — together 487 of 636, which is the single most important finding in the dataset.
5. **No individual issue without inspecting that repository first.** Screening data is not evidence of anything repository-specific; each dossier states what was and was not checked.
6. **Aggregate observations go to the policy channel**, not to individual maintainers: `HQ-SMD-SPD41@mail.nasa.gov` or the public discussion in `nasa/smd-open-science-guidelines`. NASA OIG is not an appropriate channel for a documentation gap.

**Where a contribution is likely to land** is a different question from who publishes a process, and it has its own document: [`docs/contribution-targets.md`](docs/contribution-targets.md) ranks the 209 recently active repositories by the probability that an outside pull request is reviewed, first from the captured fields and then from measured throughput for the top 15 (open issues, open PRs, merges in 90 days, distinct authors, dispatch). Its most useful output is where the two orders disagree.

Per-repository output lives in `docs/issues/silent/` (README index + 471 dossiers, grouped `no-license-active` 53 / `licensed-active` 79 / `no-license-dormant` 30 / `licensed-dormant` 32 / `abandoned` 277); the ledger `docs/contributions.md` owns method and counts. Regenerate with `tools/scan_contributions.py` then `tools/generate_silent_dossiers.py`.

#### 7.5.2 Frontend module map

Twelve modules, one page per tab, no router, no state library. Data flows one way: page → `api.ts` → backend.

| Module | Lines | Responsibility |
| --- | --- | --- |
| `App.tsx` | 55 | Tab state and the header; mounts exactly one page at a time (a tab switch unmounts, so each page refetches). |
| `api.ts` | 46 | The only place `fetch` is called. Builds query strings, passes an `AbortSignal`, throws on non-2xx. |
| `types.ts` | 141 | `Repository`, `Page<T>`, `Filters`, `Analytics`, `AnalyticsExtended` — **hand-written**, see §5.3. |
| `palette.ts` | 150 | `registerLanguages()` (sorted stable slots), `languageChip()`, `licenseChip()`, `shortLicense()`. The single source of colour. |
| `components/Chart.tsx` | 36 | ECharts wrapper: `option` in, resizing and `aria-label` handled once. Never import `echarts` outside this file and `charts/extra.ts`. |
| `charts/extra.ts` | 376 | Builders for charts 13–27, kept out of the page so `StatsPage` stays readable. |
| `pages/RegistryPage.tsx` | 245 | Table, filter controls, sort headers, paging, contribution legend. |
| `pages/RecentPage.tsx` | 120 | The 122-day window: rows plus four KPIs. |
| `pages/StatsPage.tsx` | 478 | 27 chart cards and 5 consolidated tables from one `/api/analytics` payload. |
| `styles.css`, `main.tsx`, `index.html` | — | Global styles, entry point, shell. |

The stylesheet is plain CSS with utility classes (`center`, `nowrap`, `chip`, `kpi`, `tableWrap`, `pager`). There is no CSS framework and no CSS-in-JS; adding one would be a separate decision, not a drive-by change.

#### 7.5.3 Statistics tab — what the 27 charts actually answer

The per-chart inventory is in the project README; this is the grouping, so an agent asked to "add a chart" knows which family it belongs to and which endpoint key feeds it.

| Family | Charts | Question it answers |
| --- | --- | --- |
| Volume and coverage | 1–4, 11, 23, 24 | How much is there, and what fraction has a language or a licence? (funnel + gauges + treemap) |
| Recency | 5–8, 13, 14, 15, 16 | What is alive, when was it last touched, and how is that activity distributed over time? (buckets, monthly/yearly series, month×year heatmap, cumulative curve) |
| Licence | 2, 3, 10, 18, 20 | Is licensing improving or stalled, and does it correlate with age or language? |
| Language | 4, 9, 11, 17, 19, 23 | Which languages dominate, how old are they, how many repositories each carries? (log-scaled volume vs mean age) |
| Contribution | 25, 26, 27 | Which statuses dominate, how do they distribute across age and language? (chart 25 uses a **log axis** so `gated` = 3 stays visible beside `silent` = 471) |
| Data quality | 21, 22 | Are the captured fields trustworthy? Age-unit mix, description-length spread |

Five consolidated tables pair with the charts: elapsed time, licence, age bucket × licence, contribution × elapsed time, contribution × language. **Every table and chart total must reconcile to 636** — `check_tables.py` validates shape, and each matrix is checked by hand for row/column sums after any change. Two rules came out of building it:

- A linear axis on a category with two orders of magnitude of spread hides its minority categories; use a log axis or a paired table.
- Five tables inserted in the wrong DOM order (5, 4, 1, 2, 3) rendered plausibly enough that only a numbered title exposed it. Number every element in the title, then verify the sequence.
### 7.6 Cross-project integration

```mermaid
flowchart LR
  A[Project 04<br/>Digital Twin / Simulator] -->|telemetry frames| B[(Kafka)]
  B --> C[Project 01<br/>Mission Control]
  B --> D[Project 03<br/>AI Telemetry Analyzer]
  D -->|anomaly scores| C
  E[Project 02<br/>Starlink Tracker] -->|orbital states| C
  C --> F[React dashboards]
  D --> F
  E --> G[3D globe]
```

Integration is **optional and decoupled**: each project runs standalone; the diagram describes the Phase 5 platform composition. Message schemas are the only contract. Any project must degrade gracefully when a peer is absent.

---

## 8. Development Roadmap

Full milestone detail, dependencies and exit criteria live in [`ROADMAP.md`](ROADMAP.md). Summary:

### 8.1 Phase overview

| Phase | Name | Objective | Key deliverables | Exit criteria (measurable) |
| --- | --- | --- | --- | --- |
| **1** | Knowledge Base | Establish structure, context, verified sources and educational spine. | `AI_CONTEXT.md`, governance docs, 11 top-level directories, ≥25 verified sources in `SOURCES.md`, glossary with ≥60 EN/ES terms, ≥10 discipline overview pages. | Zero broken internal links; 100% of listed sources have verification date; every page carries status/class block. |
| **2** | Data Engineering | Make public aerospace data ingestible, reproducible and licensed-clean. | Dataset registry, API registry, CelesTrak ingestion pipeline, NASA API client, unified telemetry/orbit schemas, Project 01 MVP. | Pipeline runs end-to-end from clean checkout in <15 min; schemas versioned; usage-policy compliance documented; Project 01 ingests 1 kHz simulated stream for 10 min without loss. |
| **3** | Aerospace AI | Build a defensible telemetry analytics capability. | Project 03 dataset + fault taxonomy, baseline and deep models, evaluation harness, model cards. | Reproducible metrics within ±2% across runs at fixed seed; baseline comparison table published; false-alarm budget stated; end-to-end detection demo. |
| **4** | Simulation Lab | Physics, trajectories and 3D twin. | Project 04 physics core + 3D environment; Project 02 propagation + globe; validation reports. | Trajectory regression suite passes; propagation within stated tolerance of reference implementation; 5,000+ objects rendered interactively; assumptions documented per model. |
| **5** | Aerospace Platform | Integrate projects into one coherent platform and publish the learning path. | Integrated demo (twin → Kafka → mission control + AI → dashboards), MkDocs site, course modules, release v1.0. | End-to-end scenario runs from documented steps; site builds with no warnings; bilingual parity for top-level pages; release tagged. |

### 8.2 Dependency graph

```mermaid
flowchart TD
  P1[Phase 1<br/>Knowledge Base] --> P2[Phase 2<br/>Data Engineering]
  P2 --> P3[Phase 3<br/>Aerospace AI]
  P2 --> P4[Phase 4<br/>Simulation Lab]
  P3 --> P5[Phase 5<br/>Aerospace Platform]
  P4 --> P5
```

Phase 2 is the hard gate: without stable schemas and compliant ingestion, both AI and simulation work produce unreproducible artifacts.

### 8.3 Milestone discipline

- A milestone is complete only when its **exit criteria are verifiable by a third party** using documented commands.
- Every milestone closes with a `CHANGELOG.md` entry and, if architecture changed, an ADR plus an update to this file (§10 rule R12).
- Slippage is recorded, not hidden: update the roadmap date and note the reason.

### 8.4 Change control

| Change type | Requirement |
| --- | --- |
| New top-level directory | ADR + update §4.1/§4.2 + `CHANGELOG.md` |
| New technology in the adopted stack | ADR with alternatives and license check |
| Schema change | Version bump + migration note + consumer impact list |
| Source added/removed | Update `SOURCES.md` with verification date |
| Scope change | Update §2 and §8, note in `CHANGELOG.md` |

---

## 9. Documentation and Language Policy

### 9.1 Language split

| Artifact | Language | Rationale |
| --- | --- | --- |
| Source code, identifiers, comments (non-exploratory) | English | Tooling, libraries and error messages are English; keeps diffs reviewable internationally. |
| Directory and file names | English | Cross-platform safety and stable URLs. |
| `README.md` at repository root | Bilingual (EN first, then ES) | First contact for Spanish-speaking visitors without duplicating into two sites. |
| Directory-level `README.md` | English (canonical) + `README.es.md` when the page is substantive | Mirrors structure without translation drift in the canonical file. |
| API documentation (OpenAPI, schemas) | English | Machine-readable contracts stay in one language. |
| Architecture documentation, ADRs | English | Terminology precision; ADRs are immutable records. |
| Educational guides, courses, glossary | Bilingual EN/ES | Primary teaching artifacts for a bilingual audience. |
| Commit messages, PR titles, issue labels | English | Consistent history and automation. |

### 9.2 Bilingual structure rules

1. **Mirror, don't mix.** A Spanish document is a sibling file (`README.es.md`, `guia.md`), never interleaved paragraph-by-paragraph inside the English file, except for short summary blocks.
2. **Identical technical identifiers.** Units, symbols, variable names, API endpoints, class names and citations remain unchanged across languages.
3. **One-to-one section mapping.** A translated page keeps the same heading order and numbering so diffs are reviewable side by side.
4. **Divergence is a defect.** If the English page changes materially, the Spanish page is either updated in the same PR or explicitly marked `> Spanish version outdated: <date>` at the top.
5. **No machine translation without review.** Machine-assisted drafts are allowed but must be reviewed for engineering terminology before merge.

### 9.3 Terminology control

- The canonical EN→ES glossary lives in [`10-EDUCATION-AND-RESEARCH/glossary/`](10-EDUCATION-AND-RESEARCH/glossary/).
- Preferred Spanish terms are fixed there (e.g., *empuje* for thrust, *propergol* for propellant, *apogeo/perigeo*, *vectores de estado*), and new terms must be added to the glossary in the same PR that introduces them.
- Acronyms are expanded on first use per page, in the page's language (e.g., "GNC (Guidance, Navigation and Control)" / "GNC (guiado, navegación y control)").

### 9.4 Units and numeric conventions

| Rule | Detail |
| --- | --- |
| SI first, imperial in parentheses | `70 m (229.6 ft)` — only when the source states both. |
| Units in identifiers | `altitude_m`, `velocity_ms`, `thrust_kn`; never bare `altitude`. |
| Time scales named explicitly | UTC, TAI, TT, GPS time must be stated; orbital work states the frame (e.g., TEME, ECEF, ECI/J2000). |
| Precision honesty | Do not add significant digits the source does not support. |
| Angles | Degrees in documentation, radians in code, conversion at the boundary. |

### 9.5 Document metadata block

Every substantive content page begins with:

```markdown
> Status: draft
> Class: ORIGINAL
> Verified: 2026-11-28
> Sources: see "Sources" section below
> Language: EN (ES mirror: ./README.es.md)
```

Pages without this block are considered incomplete.

---

## 10. AI Development Rules (Permanent)

These rules bind every AI agent and automation operating on this repository. They are duplicated in operational form in [`AGENTS.md`](AGENTS.md); if the two ever conflict, **this section wins**.

| ID | Rule | Verification method |
| --- | --- | --- |
| **R1** | Read `AI_CONTEXT.md` fully before making changes. | Agent states which sections informed the change. |
| **R2** | Inspect existing files before creating or replacing anything; edit rather than overwrite. | Diff shows additive change or a justified replacement. |
| **R3** | Preserve existing functionality, structure and content unless a change is explicitly requested. | No unexplained deletions; no renamed paths without an ADR. |
| **R4** | Never duplicate documentation; link to the owning document instead. | Cross-reference check (§12.5). |
| **R5** | Prefer official, first-party sources; label community sources as `COMMUNITY`. | Source class recorded in `SOURCES.md`. |
| **R6** | Verify external links and repository availability before citing; record the date and HTTP result. | `SOURCES.md` entry with `[VERIFIED: YYYY-MM-DD]`. |
| **R7** | Never fabricate specifications, capabilities, licenses, repositories, APIs or citations. Unknown → say unknown and mark `[UNVERIFIED]`. | Every numeric claim traceable to a cited document. |
| **R8** | Respect licenses and attribution; check the actual `LICENSE` file, never the README's claim. | License column filled; copyleft obligations noted. |
| **R9** | Include citations and source URLs adjacent to technical statements derived from them. | Link present within the same section as the claim. |
| **R10** | Separate verified facts, assumptions and proposals using the markers in §0. | Marker present on non-obvious claims. |
| **R11** | Provide complete, executable examples when code is requested — including dependency pins, entry point and expected output. | Example runs from a clean checkout. |
| **R12** | Include tests and validation procedures with any implementation. | Test files present; commands documented. |
| **R13** | Update `AI_CONTEXT.md` (and `CHANGELOG.md`) when architecture, scope, stack or requirements change. | Change-log entry references the section updated. |
| **R14** | Maintain consistency across all documentation: terminology, units, paths, status blocks. | Glossary and link checks pass. |
| **R15** | Never publish secrets, API keys, personal data or export-controlled details; keys go to `.env` (git-ignored) with `.env.example`. | Secret scan clean. |
| **R16** | State uncertainty explicitly and stop rather than guess when a required input is missing. | Agent reports the blocker instead of inventing data. |

### 10.1 Task loop for AI agents

1. **Orient** — read `AI_CONTEXT.md`; read the relevant directory README and any ADRs.
2. **Plan** — list files to create/modify and why; state assumptions.
3. **Check sources** — verify external references; record dates.
4. **Implement** — smallest coherent change; follow naming (§4.5) and metadata (§9.5) rules.
5. **Validate** — run link check, lint, tests, and the relevant acceptance criteria.
6. **Record** — update `CHANGELOG.md`; update `AI_CONTEXT.md` if context changed; add `SOURCES.md` entries.
7. **Report** — summarize created/modified files, verification performed, and open questions.

### 10.2 Prohibited behaviors

- Inventing a URL, paper, dataset, license, commit or benchmark.
- Presenting a proposal as an established fact or an official capability.
- Copying large verbatim blocks from `DOCS`-class sources into the repository.
- Silently changing schemas, paths or public interfaces.
- Adding a dependency without a license check and without pinning.
- Using "TODO" without an owner and an issue reference.
- Publishing performance numbers for real vehicles without a cited official document.

---

## 11. Context Files and Their Ownership

Each root file owns exactly one concern. `AI_CONTEXT.md` holds the **why and the whole**; the others hold **operational detail**.

| File | Owns | Must not contain | Update trigger |
| --- | --- | --- | --- |
| [`AI_CONTEXT.md`](AI_CONTEXT.md) | Vision, scope, classification, architecture map, stack rationale, project summaries, roadmap summary, AI rules, open questions | Step-by-step procedures, full API references, per-file changelogs | Any change to scope, architecture, stack or rules |
| [`AGENTS.md`](AGENTS.md) | Executable instructions for AI agents: pre-flight checks, allowed operations, validation commands, reporting format | Project rationale, roadmap detail | Change in workflow or tooling |
| [`ROADMAP.md`](ROADMAP.md) | Phases, milestones, deliverables, dependencies, exit criteria, dates | Technology rationale, source records | Milestone completion or re-planning |
| [`ARCHITECTURE.md`](ARCHITECTURE.md) | System decomposition, data flows, schemas, integration contracts, deployment topology, ADR index | Vision statements, marketing prose | Any design change |
| [`SOURCES.md`](SOURCES.md) | Verified sources, classes, licenses, verification log, corrections | Engineering analysis | Every source addition or re-verification |
| [`CONTRIBUTING.md`](CONTRIBUTING.md) | Contribution workflow, coding standards, review checklist, commit conventions, bilingual requirements | Project background | Process change |
| [`CHANGELOG.md`](CHANGELOG.md) | Dated record of significant changes | Planning, forward-looking work | Every merged change of substance |
| [`README.md`](README.md) | Public entry point, quick orientation, navigation, disclaimers | Internal agent rules | Structural change or new major section |

**Precedence on conflict:** `AI_CONTEXT.md` > `ARCHITECTURE.md` > `ROADMAP.md` > directory READMEs > other documents. When a lower document contradicts a higher one, fix the lower document in the same PR.

---

## 12. Workflow and Repository Conventions

### 12.1 Placement rules (where a file belongs)

| Content | Destination | Test question |
| --- | --- | --- |
| Description of a vehicle or program | `01-SPACEX/` or `02-NASA/` | Is it about a specific operator's system? |
| Discipline theory (propulsion, orbits) | `03-SPACE-ENGINEERING/` | Would it apply regardless of operator? |
| Satellite/constellation/ground-segment material | `04-SATELLITES/` | Is the subject the space or ground segment? |
| Evaluation of third-party code | `05-OPEN-SOURCE-SOFTWARE/catalog/` | Am I describing someone else's software? |
| Model, dataset, training or evaluation | `06-ARTIFICIAL-INTELLIGENCE/` | Is the contribution a learning method? |
| Physics engine, twin, renderer, mission design | `07-SIMULATION-AND-MODELING/` | Is the contribution a simulation or visualization? |
| Dataset/API registry entry, pipeline, license matrix | `08-DATASETS-AND-APIS/` | Am I describing where data comes from or how it moves? |
| Runnable application with its own stack | `09-ENGINEERING-PROJECTS/` | Does it have an entry point, tests and dependencies? |
| Teaching material, paper notes, glossary | `10-EDUCATION-AND-RESEARCH/` | Is the purpose learning or research? |
| Citation record for an external document | `11-REFERENCES/` | Am I only indexing/linking it? |

Ambiguous cases go to the **earlier** directory in the list and are cross-linked, not copied.

### 12.2 Branches and commits

| Item | Convention |
| --- | --- |
| Default branch | `main`, always releasable documentation state |
| Working branches | `docs/<scope>`, `feat/<project>-<scope>`, `fix/<scope>`, `chore/<scope>` |
| Commit subject | Imperative, ≤72 chars, English, no trailing period: `Add Starlink shell geometry notes` |
| Commit body | What changed, why, and verification performed (commands, dates) |
| Commit trailer | `Refs: #<issue>` when applicable; `Verified-URLs: n` when sources were checked |
| One logical change per commit | Documentation and its source records travel together |

### 12.3 Review checklist (human or agent)

1. Does the change belong in the chosen directory (§12.1)?
2. Does it follow naming conventions (§4.5) and metadata block (§9.5)?
3. Are new external claims cited, classified and verified?
4. Any duplicated content that should be a link instead?
5. Do internal relative links resolve? Do anchors exist?
6. Are Spanish mirrors consistent (or explicitly marked outdated)?
7. If code: does it run from a clean checkout, with tests?
8. Is `CHANGELOG.md` updated? Is `AI_CONTEXT.md` updated if context changed?

### 12.4 Definition of done

A task is done when: content exists in the correct location, conforms to conventions, all references verify, tests/lints pass, logs are updated, and the summary states what was created, modified and left open.

### 12.5 Documentation footprint rules (anti-duplication)

| Situation | Rule |
| --- | --- |
| A concept is explained in two places | Keep the fuller explanation in the owning document; the other links to it. |
| A table is needed in two places | Keep one canonical table; other pages reference the section anchor. |
| Summaries | Allowed only when they add navigational value and are marked as summaries linking to the source of truth. |
| Status information | Lives in one place (`ROADMAP.md` for phase status, `CHANGELOG.md` for history); directory READMEs do not restate it. |
| Project detail | Lives in the project README; `AI_CONTEXT.md` keeps only the one-table summary (§7). |

---

## 13. Quality Gates and Validation

### 13.1 Gates applied to every change

| Gate | Check | Tooling (planned/current) |
| --- | --- | --- |
| G1 Structure | Paths conform to §4.2/§4.5; no orphan directories | Script in `05-OPEN-SOURCE-SOFTWARE/tooling-and-devops/` (Phase 1) |
| G2 Links | No broken relative links or anchors; external links respond | `tools/check_links.py` (internal, run manually today); external check deferred to CI |
| G3 Markdown | Consistent headings, tables, code fences, no trailing whitespace | `tools/check_tables.py` (table shape, 160 tables); `markdownlint` still absent |
| G4 Metadata | Every content page has a status/class/verified block | Lint script |
| G5 Sources | Every cited URL appears in `SOURCES.md` with a date | Cross-reference script |
| G6 License | New dependencies have SPDX identifiers; copyleft flagged | Manual review + dependency report |
| G7 Code | Tests pass; lint clean; example runs | Project 05: `mvn -q package` + `tsc --noEmit` + `vite build`, run by hand. **No test suite exists** — G7 is not actually enforced for project 05 |
| G8 Secrets | No credentials committed | Secret scan |
| G9 Language | EN canonical present; ES mirror consistent or flagged | Manual review |

### 13.2 External link verification protocol

1. Request with redirects enabled; record the final URL.
2. Accept `200` as verified; treat `403` from bot-protected sites (e.g., `jpl.nasa.gov` on `HEAD`) as **verified via GET** and note the method.
3. `404`/`410` → mark `[BROKEN]`, find a replacement or remove the claim.
4. `301` to a new canonical URL → update the stored URL, keep a redirect note.
5. Never mark a link verified without an actual request in the current verification cycle.

### 13.3 Data validation

- Every ingestion pipeline validates: schema, units, ranges, timestamp monotonicity, and duplicate keys.
- Rejected records are counted and surfaced in logs and metrics — silent dropping is a defect.
- Numeric propagation is validated against reference vectors with stated tolerances.

---

## 14. Risk, Legal and Ethical Boundaries

### 14.1 Affiliation and trademark

This project is **independent**. It is not affiliated with, endorsed by, or sponsored by Space Exploration Technologies Corp. (SpaceX), NASA, ESA, JPL or any other organization. "SpaceX", "Falcon", "Starship", "Dragon", "Starlink", "NASA" and related marks belong to their owners and are used here only for identification and descriptive, educational reference.

Persistent disclaimers required in `README.md` and in `01-SPACEX/README.md`.

### 14.2 Project status labeling

Every engineering project README must state: *"Independent educational and research project. Not an official SpaceX system. Simplified models, not flight-representative."*

### 14.3 Data and export control

| Risk | Control |
| --- | --- |
| Export-controlled technical data (ITAR/EAR) | Do not host controlled data. Use only publicly released material. When unsure, exclude and flag. |
| Proprietary telemetry | Only synthetic data or clearly public transcriptions with provenance. |
| Personal data in telemetry | No real personal data; anonymize any test fixtures. |
| Regulatory claims | Never present analysis as certification or compliance evidence. |

### 14.4 Licensing risk

| Risk | Control |
| --- | --- |
| GPL code mixed into permissive modules | Dependency boundary review; GPL tools used as external binaries/services only. |
| "Publicly available" mistaken for "free to reuse" | §3 classification enforced at review. |
| No repository license yet | Blocks external reuse claims; see §15 Q1. |

### 14.5 Technical risks

| Risk | Impact | Mitigation |
| --- | --- | --- |
| Upstream API drift (e.g., NASA APOD migration, CelesTrak TLE retirement) | Broken pipelines | Adapter layer + fixtures + documented deprecation watch |
| Orbital data rate limits / blocking | Tracker failures | Cache one download per cycle, honor 403/429, offline fixtures for CI |
| Simulation credibility gap | Educational harm | Assumptions + validation section mandatory per model |
| Scope sprawl across 11 domains | Incomplete work | Phase gates in §8; each phase has bounded exit criteria |
| ML over-claiming | Misleading results | Baseline-first rule, metric definitions, false-alarm budget |

---

## 15. Unresolved Questions and Future Research

### 15.1 Open decisions (blocking)

| ID | Question | Why it matters | Proposed default |
| --- | --- | --- | --- |
| Q1 | Which license applies to original content and code? | Without a license, reuse is legally undefined; blocks `CONTRIBUTING.md` finalization and any "open" claim. | Code: Apache-2.0; content: CC BY 4.0 `[PROPOSAL]` — requires owner decision. |
| Q2 | Single repository or per-project repositories later? | Affects CI cost and release cadence. | Single repository through Phase 4; revisit at Phase 5. |
| Q3 | Which mission-control UI foundation: build with React or extend NASA Open MCT? | Open MCT (Apache-2.0) offers proven telemetry visualization; custom React offers tighter integration. | Build custom in Phase 2; evaluate Open MCT for Phase 5 consoles. |
| Q4 | Real launch telemetry sources for Project 03 | Synthetic data limits credibility; public real data is scarce. | Synthetic-first with documented fault taxonomy; add public transcription only if provenance is citable. |
| Q5 | Documentation site technology (MkDocs Material vs Docusaurus) | Determines bilingual i18n workflow. | Defer to Phase 5; keep Markdown portable either way. |

### 15.2 Research opportunities

| Area | Question worth pursuing |
| --- | --- |
| Anomaly detection | How to evaluate telemetry anomaly detectors under realistic class imbalance and alarm fatigue constraints? |
| Physics-informed ML | Can physics residuals replace labels for fault detection in ascent telemetry? |
| Constellation analytics | How do shell geometry choices trade coverage against capacity and conjunction risk, using public GP data? |
| Digital twins | What is the minimal state set for a twin to remain useful when only sparse telemetry is available? |
| Data engineering | Schema evolution strategies for high-rate telemetry with long retention. |
| Computer vision | Automated inspection of engines/structures from public imagery — feasibility and limits. |
| Education | Does a bilingual, project-based curriculum improve retention of orbital mechanics concepts? |

### 15.3 Information gaps to close

- Official SpaceX engineering documentation is limited to user guides; anything beyond them must stay `[UNVERIFIED]`.
- No official SpaceX GitHub organization was verified; assume none exists until evidence is recorded.
- Starlink constellation parameters change over time; any figure needs a dated source and a "as of" qualifier.
- ESA open-data licensing differs per product; each dataset needs its own license record.

---

## 16. Repository State Snapshot

`[VERIFIED: 2026-11-29]` — measured from the working tree, not recalled.

| Item | State |
| --- | --- |
| Git history | 25 commits on `main`, first `ce90b2f` (2026-11-29); 595 tracked files |
| Top-level directories | 11 created, each with a `README.md` index |
| Governance documents | `AI_CONTEXT.md`, `AGENTS.md`, `ROADMAP.md`, `ARCHITECTURE.md`, `SOURCES.md`, `CONTRIBUTING.md`, `CHANGELOG.md`, `README.md` |
| Project specifications | 5 project READMEs with full specs; **only Project 05 has code** |
| Code | Project 05 only: Spring Boot backend (~10 classes) + React/TypeScript frontend (12 modules, 3 pages) |
| Visual index | `docs/index.html` (English) + `docs/index.es.html` (Spanish mirror) — snapshots of this document; `AI_CONTEXT.md` remains canonical and wins on conflict |
| Source dossiers | `docs/sources/s6-nasa-github.html` — the only dossier so far, expanding `SOURCES.md` S6 |
| Repository dossiers | `docs/issues/silent/` — 1 index + 471 per-repository screening dossiers |
| Registry dataset | 636 rows × 25 columns; 44 distinct languages; 487 with no usable licence (261 unspecified + 226 "Other") |
| Contribution scan | open 14 · documented 135 · silent 471 · gated 3 · closed 13 · unscanned 0 |
| Analytics | 27 ECharts charts, 5 consolidated cross-tab tables, all totals reconciling to 636 |
| Validation tooling | `check_links.py` (internal links), `check_tables.py` (160 Markdown tables), 4 generation scripts |
| Automated tests | **None.** No unit tests, no integration tests, no CI. All verification is manual and recorded in the project README |
| Continuous integration | Not configured (Phase 2) |
| License | Not selected (Q1) — still blocking external reuse of this repository's own content |
| Next action | Project 05 debt (§7.5) or Phase 1 content: discipline overview pages, glossary expansion, source re-verification cadence |

---

## Appendix A — Resumen en Español

**Open Aerospace Engineering** es una base de conocimiento bilingüe (inglés/español) de ingeniería aeroespacial, un laboratorio de software de código abierto y un espacio de investigación aplicada en inteligencia artificial.

**Alcance.** Documentación pública y análisis de SpaceX (Falcon 9, Falcon Heavy, Starship, Dragon, Starlink), NASA y otras agencias, propulsión, mecánica orbital, satélites, aviónica y telemetría, software aeroespacial, inteligencia artificial, macrodatos, simulación y gemelos digitales, conjuntos de datos y APIs públicas, y material educativo.

**Principio central.** *Información accesible públicamente no es lo mismo que software de código abierto.* Cada artefacto se clasifica como `OFFICIAL`, `OSS`, `DOCS`, `DATA`, `COMMUNITY` u `ORIGINAL`, y se documenta su licencia y procedencia.

**Arquitectura.** Once directorios numerados (`01-SPACEX` … `11-REFERENCES`) con subdirectorios por vehículo, disciplina y tipo de recurso. Los documentos de gobierno (`AI_CONTEXT.md`, `AGENTS.md`, `ROADMAP.md`, `ARCHITECTURE.md`, `SOURCES.md`, `CONTRIBUTING.md`, `CHANGELOG.md`) viven en la raíz y no duplican información.

**Tecnologías.** Java 17+ y Spring Boot, Python y FastAPI; React, TypeScript y Three.js; PyTorch, Hugging Face, aprendizaje automático y detección de anomalías; Kafka, Spark; PostgreSQL, TimescaleDB, MongoDB; AWS, Azure, GCP; Orekit, OpenRocket, CesiumJS.

**Proyectos.** (1) Control de Misión Aeroespacial (Spring Boot, React, Kafka, PostgreSQL); (2) Rastreador de la Constelación Starlink (Python, datos orbitales públicos, visualización 3D); (3) Analizador de Telemetría con IA (detección de anomalías y analítica predictiva); (4) Gemelo Digital de Cohete (física, trayectorias, visualización); (5) Registro de Repositorios NASA — el único con código en ejecución: base MS Access de 636 repositorios consultada por un backend Spring Boot y un frontend React/TypeScript con tres pestañas (Registro, Recientes 4 meses, Estadísticas con 27 gráficos ECharts y 5 tablas consolidadas). Son proyectos educativos independientes, **no** sistemas oficiales de SpaceX ni de la NASA.

**Fases.** 1) Base de conocimiento · 2) Ingeniería de datos · 3) IA aeroespacial · 4) Laboratorio de simulación · 5) Plataforma aeroespacial.

**Reglas para agentes de IA.** Leer `AI_CONTEXT.md` antes de modificar; inspeccionar antes de crear; preservar la arquitectura; no duplicar documentación; usar fuentes oficiales; verificar enlaces; no inventar especificaciones ni licencias; respetar licencias y atribución; citar URLs; separar hechos verificados de propuestas; incluir pruebas; actualizar `AI_CONTEXT.md` ante cambios significativos.

**Aviso.** Este proyecto es independiente y no está afiliado ni respaldado por SpaceX, NASA, ESA ni JPL.

---

## Appendix B — Quickstart for a New AI Agent

```text
1. Read AI_CONTEXT.md (this file) completely.
2. Read AGENTS.md for the executable workflow.
3. Read the README of the directory you will touch.
4. Check SOURCES.md before citing anything external.
5. Plan → verify sources → implement → validate → record → report.
6. If a required fact is missing: mark [UNVERIFIED], ask, or stop. Never invent.
```

Minimum validation before reporting completion:

```bash
# structure and links (available now)
python tools/check_links.py
python tools/check_tables.py

# project 05 — the only project with code today
cd 09-ENGINEERING-PROJECTS/05-nasa-repository-registry/backend
mvn -q -DskipTests package && java -jar target/*.jar      # :8080
cd ../frontend && npm ci && npx tsc --noEmit && npx vite  # :5173
curl -s "localhost:8080/api/repositories?recent_days=122&size=1" | head -c 200

# per-project (when they gain code)
cd 09-ENGINEERING-PROJECTS/01-aerospace-mission-control && ./mvnw -q test
cd 09-ENGINEERING-PROJECTS/02-starlink-constellation-tracker && pytest -q
```

> `tools/check_structure.py` (path/metadata-block validation) and CI wiring are planned for Phase 1 completion; until they exist, perform those checks manually and record what you checked.

---

## Appendix C — Document History

| Version | Date | Change |
| --- | --- | --- |
| 1.0 | 2026-11-28 | Initial foundational context: vision, classification, architecture, stack, verified sources (including the `github.com/SpaceX` correction), four project specs, roadmap, language policy, AI rules, risks, open questions. |
| 1.1 | 2026-11-29 | Visual documentation layer (`docs/index.html` + Spanish mirror, S6 source dossier), light theme, per-source description rows. |
| 1.2 | 2026-11-29 | Registry dataset: 636-repository MS Access inventory, `nasa_github_repositories` table, generation tooling. |
| 1.3 | 2026-11-29 | Project 05 becomes real code: Spring Boot + UCanAccess backend, React frontend, 27-chart statistics tab, MS Access rules in §5.6, frontend conventions in §5.3.1. |
| 1.4 | 2026-11-29 | Contribution-status model (§7.5.1): scan method, six-status derivation, interpretation rules, 42-repository README-fallback correction, 471 per-repository dossiers, contribution analytics. |
| 1.5 | 2026-11-29 | Recent-window tab (four months, 122 days from the snapshot), `recent_days` parameter, KPI-scoping rule, analytics inventory (§7.5.2), state snapshot refreshed to measured values. |

**Maintenance contract:** this document is updated in the same pull request as the change it describes. A stale `AI_CONTEXT.md` is treated as a defect, not a backlog item.
