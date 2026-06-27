# FLAI AI Layer Roadmap

This document turns the community-kit notes into a realistic roadmap for the current `flymind-project/flymind-ai` repository.

## Current GitHub Shape

As of this update, `flymind-ai` is the active public AI-layer repository. The specialized repositories below are planned open-layer surfaces, not current dependencies.

For now, starter implementations live inside this repo:

- `rig-spec/` for the Rig schema, validator, template, and Cessna 182 example.
- `benchmarks/asr-atc/` for the starter ASR/ATC task and scorer.

## Planned Open Repositories

| Repository | What it is | Open to contributors |
| --- | --- | --- |
| `flymind-ai` | AI-layer hub, community files, roadmap, early examples, starter benchmark/spec code | Yes |
| `flai-rig-spec` | Rig / vehicle-abstraction spec and reference rigs | Planned |
| `flai-scenarios` | Open scenario library for fixed-wing decision cases | Planned |
| `flai-benchmark` | Benchmark tasks, scorers, leaderboard, result submissions | Planned |
| `flai-docs` | Documentation site and tutorials | Planned |

Private repositories, if created, should remain outside the public contribution surface: production flight cognition, AEWM, real flight data, certification assets, and production deployment.

## Current In-Repo Directory Shape

```text
flymind-ai/
|-- benchmarks/
|   `-- asr-atc/
|       |-- README.md
|       |-- score.py
|       |-- task.yaml
|       `-- sample/
|           |-- pred.json
|           `-- ref.json
|-- rig-spec/
|   |-- README.md
|   |-- requirements.txt
|   |-- validate.py
|   |-- spec/
|   |   |-- rig.schema.json
|   |   `-- SPEC.md
|   `-- rigs/
|       |-- _TEMPLATE/rig.yaml
|       `-- cessna-182/rig.yaml
`-- examples/
    `-- framework_sample.py
```

## Suggested Future Repo Shape

### `flai-rig-spec`

```text
flai-rig-spec/
|-- spec/
|   |-- rig.schema.json
|   `-- SPEC.md
|-- rigs/
|   |-- _TEMPLATE/rig.yaml
|   `-- cessna-182/rig.yaml
|-- validate.py
`-- README.md
```

### `flai-scenarios`

```text
flai-scenarios/
|-- schema/scenario.schema.json
|-- scenarios/
|   |-- _TEMPLATE/
|   `-- kpao-coastal-stratus/
|-- validate.py
`-- README.md
```

### `flai-benchmark`

```text
flai-benchmark/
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

### `flai-docs`

```text
flai-docs/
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
- Add the first rig-spec schema draft and validator.
- Add one benchmark task with a tiny public sample and deterministic scorer.
- Exit: an outside developer can clone `flymind-ai`, run the sample scorer, validate the sample rig, and understand what exists versus what is planned.

### M1: First Open Tasks

- Harden the `asr-atc` benchmark task with documented normalization and tests.
- Add a documented submission format and model-card template.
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
