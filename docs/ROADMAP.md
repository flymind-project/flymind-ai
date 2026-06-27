# Flymind AI Roadmap

This document turns the community-kit notes into a realistic roadmap for the current `flymind-project/flymind-ai` repository.

## Current GitHub Shape

As of this update, the public GitHub account has `flymind-ai` as the active public repository. The specialized repositories below are planned open-layer surfaces, not current dependencies.

## Planned Open Repositories

| Repository | What it is | Open to contributors |
| --- | --- | --- |
| `flymind-ai` | Project hub, community files, roadmap, early examples | Yes |
| `flymind-rig-spec` | Rig / vehicle-abstraction spec and reference rigs | Planned |
| `flymind-scenarios` | Open scenario library for fixed-wing decision cases | Planned |
| `flymind-benchmark` | Benchmark tasks, scorers, leaderboard, result submissions | Planned |
| `flymind-docs` | Documentation site and tutorials | Planned |

Private repositories, if created, should remain outside the public contribution surface: Flymind Core, AEWM, real flight data, certification assets, and production deployment.

## Suggested Directory Shape

### `flymind-rig-spec`

```text
flymind-rig-spec/
|-- spec/
|   |-- rig.schema.json
|   `-- SPEC.md
|-- rigs/
|   |-- _TEMPLATE/rig.yaml
|   `-- cessna-182/rig.yaml
|-- validate.py
`-- README.md
```

### `flymind-scenarios`

```text
flymind-scenarios/
|-- schema/scenario.schema.json
|-- scenarios/
|   |-- _TEMPLATE/
|   `-- kpao-coastal-stratus/
|-- validate.py
`-- README.md
```

### `flymind-benchmark`

```text
flymind-benchmark/
|-- tasks/
|   |-- asr-atc/
|   |-- instrument-read/
|   `-- forecast-10min/
|-- leaderboard/
|   |-- leaderboard.json
|   `-- submissions/
|-- .github/workflows/score-submission.yml
`-- README.md
```

### `flymind-docs`

```text
flymind-docs/
|-- docs/
|   |-- index.md
|   |-- getting-started.md
|   |-- contribute-a-rig.md
|   |-- contribute-a-scenario.md
|   `-- submit-to-benchmark.md
|-- mkdocs.yml
`-- README.md
```

## Milestones

Dates are targets. Exit criteria matter more than calendar dates.

### M0: Foundation

- Install community files, issue forms, labels, and contribution rules.
- Publish a clear open/closed boundary.
- Define the first rig-spec schema draft.
- Add a validator path for future rig and scenario files.
- Exit: an outside developer can understand what exists, what is planned, and how to contribute without guessing.

### M1: First Open Tasks

- Add one reproducible benchmark task with a tiny public sample.
- Add deterministic scoring and a documented submission format.
- Add initial scenario schema and seed scenarios.
- Exit: at least one external result submission can be validated and reviewed.

### M2: Rigs and Perception

- Merge at least two public-source reference rigs.
- Add an instrument-reading benchmark task with a small labeled sample.
- Exit: contributors can add rigs and perception samples through documented PR flows.

### M3: Forecast Evaluation

- Add a forecast-style benchmark with predicted-vs-actual scoring.
- Publish docs for the full contributor loop.
- Exit: benchmark, rig, scenario, and docs loops are all usable by external contributors.

## Seed Issue Themes

- Scaffold community files and CI.
- Define rig schema v0.1.
- Add a public-source Cessna 182 reference rig.
- Define `asr-atc` benchmark structure and scorer.
- Add a public baseline model card.
- Add leaderboard and CI scoring.
- Add data loader design notes for public ATC datasets.
- Add scenario schema and seed scenarios.
- Add docs for first-time contributors.

Keep all issues scoped to the open layer.
