# 06 — Artificial Intelligence

> Status: scaffold · Class: `ORIGINAL` + `OSS` · Verified: 2026-11-28

Applied machine learning for aerospace engineering data. The emphasis is on **defensible evaluation**, not model novelty.

## Subdirectories

| Directory | Scope | Baseline requirement |
| --- | --- | --- |
| [`machine-learning/`](machine-learning/) | Classical methods: regression, trees, clustering, PCA residuals | Must exist before any deep model |
| [`deep-learning/`](deep-learning/) | Sequence models, autoencoders, transformers, physics-informed networks | Compared against the ML baseline |
| [`computer-vision/`](computer-vision/) | Inspection imagery, plume/landing analysis, remote sensing | Human-labeled reference set |
| [`predictive-analytics/`](predictive-analytics/) | RUL estimation, degradation trends, forecasting | Held-out time window |
| [`anomaly-detection/`](anomaly-detection/) | Unsupervised/weakly supervised detection on multivariate telemetry | Precision/recall at stated false-alarm budget |
| [`mlops/`](mlops/) | Experiment tracking, model registry, serving, drift monitoring | Reproducible runs |

## Mandatory ML rules

| # | Rule | Why |
| --- | --- | --- |
| M1 | Baseline before deep model. | A deep model that cannot beat PCA residuals is not progress. |
| M2 | Time-based splits only. | Random splits on time series leak future information. |
| M3 | No target leakage through windows, normalization or features. | Subtle leakage invalidates every reported metric. |
| M4 | State the metric definition and the operating threshold. | "Accuracy" is meaningless on imbalanced anomaly data. |
| M5 | Report false-alarm rate and detection delay, not only recall. | Operators act on alarms; alarm fatigue is the real failure mode. |
| M6 | Record dataset hash, seed and environment with every result. | Otherwise the number is unreproducible. |
| M7 | Every shipped model gets a model card and a dataset card. | Intended use and limitations must be explicit. |
| M8 | Synthetic data must be labeled as synthetic everywhere it appears. | Never let simulated results read as flight evidence. |

## What belongs here

- Reproducible notebooks/pipelines tied to a dataset in [`08-DATASETS-AND-APIS/`](../08-DATASETS-AND-APIS/).
- Evaluation harnesses and metric implementations with unit tests.
- Model cards, dataset cards, experiment reports.
- Serving code that conforms to the contracts in [`ARCHITECTURE.md`](../ARCHITECTURE.md) §4.

## What does not belong here

- Model code without a dataset definition and an evaluation.
- Screenshots of training curves as the only evidence.
- Claims of "AI-powered" capability with no measured baseline.
- Downloaded model weights committed to the repository (use a registry or a download script).

## Evaluation report template

```markdown
## Experiment: <name>
- Dataset: <id, hash, split strategy>
- Baseline: <method, metrics>
- Model: <architecture, parameters, seed>
- Metrics: precision / recall @ false-alarm budget / detection delay / PR-AUC
- Failure analysis: <where it misses, where it false-alarms, why>
- Limitations: <regime, data assumptions>
- Reproduction: <command>
```

## Sources

- PyTorch — <https://pytorch.org/>
- Hugging Face — <https://huggingface.co/>
- Project 03 specification — [`09-ENGINEERING-PROJECTS/03-ai-rocket-telemetry-analyzer/`](../09-ENGINEERING-PROJECTS/03-ai-rocket-telemetry-analyzer/)

Framework licenses must be verified before adoption and recorded in [`SOURCES.md`](../SOURCES.md).
