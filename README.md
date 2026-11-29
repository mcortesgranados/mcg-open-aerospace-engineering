# Open Aerospace Engineering

**Open Knowledge, Research, Software and AI Laboratory for Aerospace Engineering.**

A public, bilingual (English / Spanish) knowledge base and open-source laboratory covering rocket engineering, orbital mechanics, satellites, avionics, aerospace software and applied artificial intelligence.

> **Independent project.** Not affiliated with, endorsed by, or sponsored by Space Exploration Technologies Corp. (SpaceX), NASA, ESA, JPL or any other organization. Names and marks are used only for identification and descriptive, educational reference. See [AI_CONTEXT.md §14](AI_CONTEXT.md#14-risk-legal-and-ethical-boundaries).

---

## What this repository is

| Layer | Content |
| --- | --- |
| **Knowledge** | Verified, cited documentation on vehicles, programs, disciplines and standards |
| **Software** | Evaluated open-source projects plus original, runnable implementations |
| **Data** | Public datasets and APIs with explicit provenance, licensing and update cadence |
| **Intelligence** | Machine learning, simulation and 3D visualization applied to real engineering problems |

**Core principle:** *publicly accessible information is not open-source software.* Every artifact is classified as `OFFICIAL`, `OSS`, `DOCS`, `DATA`, `COMMUNITY` or `ORIGINAL`, with its license and source recorded.

## Start here

| I want to… | Go to |
| --- | --- |
| Understand the project fully (required before contributing) | [`AI_CONTEXT.md`](AI_CONTEXT.md) |
| Contribute | [`CONTRIBUTING.md`](CONTRIBUTING.md) |
| Know what is planned and when | [`ROADMAP.md`](ROADMAP.md) |
| Understand how components fit together | [`ARCHITECTURE.md`](ARCHITECTURE.md) |
| Check a source, license or verification date | [`SOURCES.md`](SOURCES.md) |
| See what changed | [`CHANGELOG.md`](CHANGELOG.md) |
| Work as an AI coding agent | [`AGENTS.md`](AGENTS.md) |
| See where outside contributions are actually welcome | [`docs/contributions.md`](docs/contributions.md) |
| See a visual snapshot of current progress | [`docs/index.html`](docs/index.html) — open in a browser, no build step |

## Repository map

| Directory | Scope |
| --- | --- |
| [`01-SPACEX/`](01-SPACEX/) | Falcon 9, Falcon Heavy, Starship, Dragon, Starlink, missions and operations |
| [`02-NASA/`](02-NASA/) | Programs, software catalog, data and APIs, technical reports |
| [`03-SPACE-ENGINEERING/`](03-SPACE-ENGINEERING/) | Propulsion, orbital mechanics, structures, avionics & GNC, communications, thermal, safety |
| [`04-SATELLITES/`](04-SATELLITES/) | Constellations, platforms, ground segment, tracking and orbits |
| [`05-OPEN-SOURCE-SOFTWARE/`](05-OPEN-SOURCE-SOFTWARE/) | Evaluated open-source projects, aerospace libraries, simulation tools, devops |
| [`06-ARTIFICIAL-INTELLIGENCE/`](06-ARTIFICIAL-INTELLIGENCE/) | ML, deep learning, computer vision, predictive analytics, anomaly detection, MLOps |
| [`07-SIMULATION-AND-MODELING/`](07-SIMULATION-AND-MODELING/) | Flight dynamics, digital twins, 3D visualization, CFD and thermal, mission design |
| [`08-DATASETS-AND-APIS/`](08-DATASETS-AND-APIS/) | Dataset and API registry, data engineering, licensing and provenance |
| [`09-ENGINEERING-PROJECTS/`](09-ENGINEERING-PROJECTS/) | Four runnable engineering projects |
| [`10-EDUCATION-AND-RESEARCH/`](10-EDUCATION-AND-RESEARCH/) | Guides, courses, papers, student projects, bilingual glossary |
| [`11-REFERENCES/`](11-REFERENCES/) | Curated reference library (vendor guides, agency documents, standards, bibliography) |

## Engineering projects

| Project | Stack | Focus |
| --- | --- | --- |
| [Aerospace Mission Control](09-ENGINEERING-PROJECTS/01-aerospace-mission-control/) | Spring Boot · React · Kafka · PostgreSQL/TimescaleDB | Telemetry ingest, alerting, mission analytics |
| [Starlink Constellation Tracker](09-ENGINEERING-PROJECTS/02-starlink-constellation-tracker/) | Python · FastAPI · Three.js | Orbital propagation, constellation visualization, pass prediction |
| [AI Rocket Telemetry Analyzer](09-ENGINEERING-PROJECTS/03-ai-rocket-telemetry-analyzer/) | PyTorch · scikit-learn · FastAPI · Kafka | Anomaly detection, predictive analytics, explainability |
| [Rocket Digital Twin](09-ENGINEERING-PROJECTS/04-rocket-digital-twin/) | Python · Three.js | Flight dynamics, trajectory simulation, 3D engineering visualization |
| [NASA Repository Registry](09-ENGINEERING-PROJECTS/05-nasa-repository-registry/) | Spring Boot · React · UCanAccess | Query UI over the 636-repository Access registry |

All four are **independent educational and research projects**, not official SpaceX systems, and use simplified models that are not flight-representative.

## Status

Early stage: Phase 1 (Knowledge Base). Code projects are specified but not yet implemented. See [`ROADMAP.md`](ROADMAP.md).

## License

Not yet selected — see [AI_CONTEXT.md Q1](AI_CONTEXT.md#151-open-decisions-blocking). Until a repository license is added, no reuse rights are granted for original content.

---

# Español

**Open Aerospace Engineering** es una base de conocimiento bilingüe (inglés/español), un laboratorio de software de código abierto y un espacio de investigación aplicada en inteligencia artificial para ingeniería aeroespacial.

## Qué contiene

| Capa | Contenido |
| --- | --- |
| **Conocimiento** | Documentación verificada y citada sobre vehículos, programas, disciplinas y normas |
| **Software** | Proyectos de código abierto evaluados e implementaciones originales ejecutables |
| **Datos** | Conjuntos de datos y APIs públicas con procedencia, licencia y cadencia de actualización |
| **Inteligencia** | Aprendizaje automático, simulación y visualización 3D aplicados a problemas reales |

**Principio central:** *la información accesible públicamente no es software de código abierto.* Cada artefacto se clasifica como `OFFICIAL`, `OSS`, `DOCS`, `DATA`, `COMMUNITY` u `ORIGINAL`, registrando su licencia y su fuente.

## Por dónde empezar

- [`AI_CONTEXT.md`](AI_CONTEXT.md) — contexto completo del proyecto (lectura obligatoria antes de contribuir). Resumen en español en el [Apéndice A](AI_CONTEXT.md#appendix-a--resumen-en-español).
- [`ROADMAP.md`](ROADMAP.md) — fases, hitos y criterios de finalización.
- [`SOURCES.md`](SOURCES.md) — fuentes verificadas, licencias y fechas de verificación.
- [`CONTRIBUTING.md`](CONTRIBUTING.md) — cómo contribuir.
- [`docs/index.es.html`](docs/index.es.html) — índice visual del estado actual del proyecto (versión en español; se abre en el navegador).

## Alcance

SpaceX (Falcon 9, Falcon Heavy, Starship, Dragon, Starlink), NASA y agencias internacionales, propulsión, mecánica orbital, satélites y seguimiento, aviónica y telemetría, software aeroespacial, inteligencia artificial, macrodatos, simulación y gemelos digitales, datos y APIs públicas, y recursos educativos.

## Aviso importante

Proyecto **independiente**. No está afiliado ni respaldado por SpaceX, NASA, ESA ni JPL. Los proyectos de ingeniería son educativos, utilizan modelos simplificados y **no** son representativos de vuelo.
