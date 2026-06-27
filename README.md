# Flymind AI

Flymind AI is the public development hub for Flymind's open fixed-wing autonomy infrastructure.

The open layer is for simulation, benchmarks, aircraft abstraction, safety evaluation, documentation, and contribution workflows. It should help pilots, researchers, builders, and operators evaluate aviation autonomy in a transparent and reproducible way.

The closed layer stays closed: production flight cognition, AEWM, real flight data pipelines, certification work, and production autonomy deployment are not part of this repository.

## Current Status

This repository is currently the public hub for the project. It contains:

- A project overview and contribution boundary.
- Community contribution guidelines.
- Issue templates and labels for human-friendly triage.
- A small framework example in `examples/`.
- Roadmap notes for future open repositories.

The planned split into `flymind-rig-spec`, `flymind-scenarios`, `flymind-benchmark`, and `flymind-docs` is a roadmap, not a claim that those repositories already exist.

## Open Layer

- Rig / vehicle-abstraction spec.
- Fixed-wing autonomy scenarios.
- Simulation-first benchmark.
- Safety evaluation tools.
- Documentation and contribution guides.

## Closed Layer

- Flymind Core.
- AEWM flight-data world model.
- Real flight data pipeline.
- Certification stack.
- Production autonomy deployment.

## Repository Roadmap

| Repository | Purpose | Status |
| --- | --- | --- |
| `flymind-ai` | Public project hub, manifesto, community files, early examples | Active |
| `flymind-rig-spec` | Aircraft abstraction interface and reference rigs | Planned |
| `flymind-scenarios` | Open autonomy scenario library | Planned |
| `flymind-benchmark` | Fixed-wing autonomy evaluation tasks and submissions | Planned |
| `flymind-docs` | Documentation site | Planned |

## For Developers

Start here:

- Read [CONTRIBUTING.md](CONTRIBUTING.md) before opening an issue or PR.
- Review [docs/ROADMAP.md](docs/ROADMAP.md) for the proposed repo split and milestones.
- Review [docs/REFERENCE_RESOURCES.md](docs/REFERENCE_RESOURCES.md) for libraries and public resources that were checked before being referenced.
- Run the sample:

```bash
python3 examples/framework_sample.py
```

Expected output:

```text
hold-course-after-disturbance: PASS
```

## Safety Boundary

Nothing in this repository should be represented as certified flight software, navigation software, or an aircraft control system. Public work here is simulation-first and advise-only unless explicitly documented otherwise in a future certified deployment context.
