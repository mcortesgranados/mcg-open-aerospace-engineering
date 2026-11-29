# 10 — Education and Research

> Status: scaffold · Class: `ORIGINAL` + `DOCS` · Verified: 2026-11-28

Teaching material, research notes and the bilingual glossary. This is where the repository becomes usable by someone who is learning, not only by someone who already knows.

## Subdirectories

| Directory | Scope | Format |
| --- | --- | --- |
| [`guides/`](guides/) | Step-by-step engineering guides (how to propagate an orbit, how to size a link budget) | Task-oriented, runnable |
| [`courses/`](courses/) | Structured curricula with modules, prerequisites, labs | Module per topic, assessment per module |
| [`research-papers/`](research-papers/) | Paper summaries, reproduction notes, original research | Claim → method → result → limits |
| [`student-projects/`](student-projects/) | Assignment briefs and rubrics tied to the engineering projects | Brief + rubric + expected deliverables |
| [`glossary/`](glossary/) | Bilingual EN/ES terminology, units, symbols | Alphabetical, cross-linked |

## Educational standards

| Requirement | Detail |
| --- | --- |
| Objectives first | Every module states what the learner can do afterwards |
| Prerequisites explicit | Tools, math and prior modules listed |
| Runnable examples | Commands and expected output, not pseudo-code |
| Units always | Every number carries a unit |
| Failure modes taught | What goes wrong and how to notice it |
| Assessment | Exercise + rubric + reference solution sketch |
| Bilingual | EN canonical; ES mirror with identical structure |

## Course module template

```markdown
# Module: <title>
## Objectives
## Prerequisites
## Concepts
## Worked example
## Lab
## Common mistakes
## Assessment (rubric)
## Sources
```

## Research note template

```markdown
# <title>
- Question:
- Claim:
- Method:
- Data (class, source, version):
- Result:
- Threats to validity:
- Reproduction:
- Sources:
```

## What does not belong here

- Opinion pieces without evidence.
- Paper abstracts copied verbatim (summarize and cite).
- Tutorials that duplicate a project README's quickstart — link instead.

## Sources

Terminology and technical claims in this directory follow the same rules as the rest of the repository: verified sources registered in [`SOURCES.md`](../SOURCES.md), with markers from [`AI_CONTEXT.md`](../AI_CONTEXT.md#0-how-to-use-this-document) for anything unverified.
