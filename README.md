# FLAI AI Layer

`flymind-ai` is the public AI-layer repository for FLAI, an open fixed-wing autonomy infrastructure project.

This repo focuses on the open evaluation edge: simulation, benchmarks, aircraft abstraction, safety evaluation, documentation, and contribution workflows. It should help pilots, researchers, builders, and operators evaluate aviation autonomy in a transparent and reproducible way.

The production layer stays closed: production flight cognition, AEWM, real flight data pipelines, certification work, and production autonomy deployment are not part of this repository.

## Current Status

This repository currently contains:

- Project overview and contribution boundary.
- Community contribution guidelines.
- Issue templates and labels for human-friendly triage.
- A small framework example in `examples/`.
- A starter Rig spec in `rig-spec/`.
- A starter ASR/ATC benchmark task in `benchmarks/asr-atc/`.
- Roadmap notes for future open repositories.

The planned split into `flai-rig-spec`, `flai-scenarios`, `flai-benchmark`, and `flai-docs` is a roadmap, not a claim that those repositories already exist.

## Open Layer

- Rig / vehicle-abstraction spec.
- Fixed-wing autonomy scenarios.
- Simulation-first benchmark tasks.
- Safety evaluation tools.
- Documentation and contribution guides.

## Closed Layer

- Production flight cognition.
- AEWM flight-data world model.
- Real flight data pipeline.
- Certification stack.
- Production autonomy deployment.

## Repository Roadmap

| Repository | Purpose | Status |
| --- | --- | --- |
| `flymind-ai` | Public AI-layer hub, community files, early examples, starter benchmark/spec code | Active |
| `flai-rig-spec` | Aircraft abstraction interface and reference rigs | Planned |
| `flai-scenarios` | Open autonomy scenario library | Planned |
| `flai-benchmark` | Fixed-wing autonomy evaluation tasks and submissions | Planned |
| `flai-docs` | Documentation site | Planned |

## For Developers

Start here:

- Read [CONTRIBUTING.md](CONTRIBUTING.md) before opening an issue or PR.
- Review [docs/ROADMAP.md](docs/ROADMAP.md) for the proposed repo split and milestones.
- Review [docs/REFERENCE_RESOURCES.md](docs/REFERENCE_RESOURCES.md) for libraries and public resources that were checked before being referenced.
- Run the framework sample:

```bash
python3 examples/framework_sample.py
```

- Run the ASR/ATC scorer sample:

```bash
python3 benchmarks/asr-atc/score.py \
  --pred benchmarks/asr-atc/sample/pred.json \
  --ref benchmarks/asr-atc/sample/ref.json
```

- Validate the Cessna 182 rig after installing the rig-spec dev dependencies:

```bash
python3 -m pip install -r rig-spec/requirements.txt
python3 rig-spec/validate.py rig-spec/rigs/cessna-182/rig.yaml
```

## Safety Boundary

Nothing in this repository should be represented as certified flight software, navigation software, or an aircraft control system. Public work here is simulation-first and advise-only unless explicitly documented otherwise in a future certified deployment context.
