# Contributing to Flymind AI

Thanks for helping build Flymind's open fixed-wing autonomy infrastructure.

The project follows one boundary: open the evaluation edge, keep the production core closed. Public contributions should improve simulation, benchmarking, aircraft abstraction, documentation, and safety evaluation. They should not expose or imply access to production flight cognition, AEWM, proprietary flight data, or certification assets.

## What You Can Contribute

| Area | Contributions we welcome |
| --- | --- |
| Rig / vehicle abstraction | Schema proposals, reference rigs, validator improvements, public-source citations |
| Scenarios | Realistic fixed-wing decision scenarios using public and anonymized data |
| Benchmarks | Task definitions, deterministic scorers, sample submissions, leaderboard tooling |
| Safety evaluation | Checks, validators, documentation, red-team cases, failure-mode descriptions |
| Docs | Tutorials, examples, plain-English explanations for pilots and developers |

## Out of Scope

PRs or issues will be closed if they include or request:

- Production flight-cognition Core code.
- AEWM training code, model weights, or internal architecture details.
- Proprietary or operational flight data, including cockpit audio/video, QAR/FOQA logs, real pilot decision labels, or private operator data.
- Anything that commands an aircraft or presents this repository as certified navigation or flight-control software.
- Copyrighted source text copied verbatim from manuals, briefings, or protected documents.

## Data and Safety Rules

1. No raw audio, video, or personally identifiable information in this repository.
2. Use openly licensed or public-domain data only, and document the source.
3. Benchmark submissions should be results, predictions, metrics, and model cards, not bundled datasets.
4. Anonymize scenarios so they do not identify a real flight, pilot, or operator.
5. Keep examples simulation-first and advise-only.

## How to Contribute

1. Open or claim an issue.
2. Create a focused branch, for example `docs/roadmap-clarity` or `scenario/kpao-stratus`.
3. Make a small, reviewable change.
4. Run the relevant local checks. If no project-specific checks exist yet, at minimum run any example or script you touched.
5. Open a PR and link the issue.

## Contribution Standards

- Rigs and scenarios should validate against their schema once the schema exists.
- Numeric aircraft fields should cite public sources in comments or nearby documentation.
- Benchmark scorers should be deterministic and covered by tests.
- Model cards should include model name, version/checkpoint, preprocessing, hardware, metrics, and reproduction commands.
- Documentation should be direct, accurate, and clear about what exists today versus what is planned.

## Licensing

This repository is licensed under Apache-2.0. By contributing, you agree that your contribution is licensed under Apache-2.0.
