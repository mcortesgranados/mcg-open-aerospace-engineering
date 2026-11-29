# Project 03 — AI Rocket Telemetry Analyzer

> Status: specified (not implemented) · Class: `ORIGINAL` · Phase: 3 · Verified: 2026-11-28
>
> **Independent educational project. Not an official SpaceX system. Trained on synthetic data; results are not evidence about real vehicles.**

Telemetry analytics for anomaly detection, predictive analysis and engineering visualization — built around a defensible evaluation methodology.

---

## 1. Purpose

Answer one question honestly: *can a model detect an incipient fault in multivariate ascent telemetry earlier or more reliably than a simple baseline, at an operationally acceptable false-alarm rate?* Everything else is scaffolding around that question.

## 2. Architecture

```mermaid
flowchart LR
  GEN[Fault-injecting simulator] --> DS[(Dataset<br/>labeled, versioned)]
  DS --> FEAT[Feature pipeline<br/>windowing · normalization]
  FEAT --> BASE[Baselines<br/>PCA · IForest · thresholds]
  FEAT --> DEEP[Deep models<br/>autoencoder · sequence]
  BASE --> EVAL[Evaluation harness]
  DEEP --> EVAL
  EVAL --> REG[(Model registry + cards)]
  REG --> SERVE[FastAPI scoring service]
  K[(Kafka telemetry.raw)] --> SERVE
  SERVE --> OUT[(telemetry.scores)]
  OUT --> DASH[Dashboard overlay]
```

Offline training and online scoring share the **same feature code** — divergence between them is a defect.

## 3. Technologies

| Layer | Choice | Note |
| --- | --- | --- |
| Language | Python 3.11+ | — |
| ML | scikit-learn (baselines), PyTorch (deep) | Baseline-first rule |
| Data | NumPy, Pandas, Hugging Face `datasets` (candidate) | Dataset versioning by hash |
| Serving | FastAPI | Contract shared with Project 01 |
| Streaming | Kafka | Optional; batch mode must work |
| Tracking | MLflow-compatible or file-based manifest | Reproducibility over tooling prestige |
| Dashboard | React + TypeScript | Overlays anomaly scores on telemetry charts |

## 4. Data sources

| Source | Class | Notes |
| --- | --- | --- |
| Synthetic telemetry with injected faults | `ORIGINAL` | Default. Deterministic seeds, documented fault taxonomy |
| Public launch telemetry transcriptions | `DOCS` | Optional; requires provenance and permission; must be labeled |
| External public datasets | `DATA` | Only with recorded license and attribution |

## 5. Fault taxonomy (initial)

| Fault | Signature | Detection challenge |
| --- | --- | --- |
| Sensor drift | Slow bias growth | Confused with normal regime change |
| Stuck sensor | Constant value | Trivial alone, ambiguous with steady-state channels |
| Valve degradation | Reduced response to command | Requires command/response pairing |
| Thrust shortfall | Lower acceleration vs. expected | Confounded by mass and drag |
| Propellant leak | Anomalous mass/flow derivative | Small signal, high noise |
| Oscillation / instability | Growing periodic component | Requires spectral features |
| Thermal excursion | Rising temperature beyond trend | Slow, correlated with others |

Each fault is parameterized: onset time, magnitude, ramp rate, affected channels. Coverage is reported as a matrix, not a single number.

## 6. Functional requirements

| ID | Requirement | Acceptance |
| --- | --- | --- |
| FR-1 | Reproducible dataset generation | Same seed + config → identical hash |
| FR-2 | Baseline models on the same harness | Metric table with confidence intervals |
| FR-3 | Deep model compared against baselines | Result reported even if worse |
| FR-4 | Detection metrics at a stated false-alarm budget | Precision/recall, PR-AUC, detection delay, time-to-detect |
| FR-5 | Channel attribution per alert | Top-k contributing channels with magnitude |
| FR-6 | Online scoring with latency budget | p95 < 100 ms per window |
| FR-7 | Model and dataset cards | Present for every shipped artifact |
| FR-8 | Drift monitoring | Score distribution and feature drift reported per run |

## 7. Directory structure

```text
03-ai-rocket-telemetry-analyzer/
├── README.md
├── pyproject.toml
├── data/
│   ├── simulator.py           # fault-injecting generator
│   ├── taxonomy.yaml          # fault definitions
│   └── schema.json            # telemetry contract
├── features/
│   ├── windows.py
│   └── normalization.py
├── models/
│   ├── baselines/             # pca, iforest, thresholds
│   ├── deep/                  # autoencoder, sequence model
│   └── registry/              # manifests + cards
├── evaluation/
│   ├── metrics.py
│   ├── splits.py              # time-based only
│   └── reports/
├── serving/
│   ├── main.py                # FastAPI
│   └── consumer.py            # Kafka → scores
├── dashboard/
│   └── src/
├── tests/
└── docs/
    ├── problem-framing.md
    ├── evaluation.md
    └── limitations.md
```

## 8. Roadmap

| Milestone | Deliverable | Exit criteria |
| --- | --- | --- |
| M1 | Simulator + fault taxonomy | Deterministic; fault matrix documented |
| M2 | Baselines + evaluation harness | Metric table published; leakage tests pass |
| M3 | Deep model | Beats best baseline on ≥1 metric, or documents why not |
| M4 | Explainability | Attribution available per alert |
| M5 | Serving | Latency budget met; contract tests pass |
| M6 | Drift + retraining study | Report on score drift under regime shift |

## 9. Testing strategy

| Level | Scope | Method |
| --- | --- | --- |
| Feature correctness | Windowing, normalization, no leakage | Unit tests + explicit leakage guard tests |
| Determinism | Same seed → same metrics | CI regression on fixed evaluation set |
| Metric implementation | Precision/recall/delay definitions | Hand-computed cases |
| Serving | Contract + latency | pytest + timing assertions |
| End-to-end | Injected fault detected | Scenario test with known onset |

Metric regressions beyond tolerance fail CI.

## 10. Documentation requirements

- Problem framing: what is being detected, for whom, with what cost of error.
- Evaluation document: metric definitions, splits, thresholds, why.
- Model cards and dataset cards.
- Reproduction guide: exact commands, environment, expected runtime.
- Limitations: synthetic-only evidence, regime coverage, unresolved failure modes.
- Spanish README (`README.es.md`).
