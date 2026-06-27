# Reference Resources

This file lists external libraries and public resources that are referenced in roadmap or issue-planning material. The goal is to avoid imaginary dependencies and make future implementation choices auditable.

## Verified Package Names

These package or project names were checked before being referenced:

| Name | Ecosystem | Intended use |
| --- | --- | --- |
| `jiwer` | Python / PyPI | Word error rate and ASR text metrics |
| `scipy` | Python / PyPI | Signal processing, including filter design via `scipy.signal` |
| `pyloudnorm` | Python / PyPI | EBUR128-style loudness normalization |
| `transformers` | Python / PyPI | Model loading and ASR baseline experiments |
| `datasets` | Python / PyPI | Dataset loading wrappers for public corpora |
| `mkdocs` | Python / PyPI | Static documentation site |
| `github-label-sync` | npm | Applying labels from `.github/labels.yml` |
| `crazy-max/ghaction-github-labeler` | GitHub Action | Alternative label sync action |
| `actions/checkout` | GitHub Action | CI repository checkout |
| `actions/setup-python` | GitHub Action | CI Python runtime setup |

Current code in `benchmarks/asr-atc/score.py` uses only the Python standard library. Current rig validation uses `pyyaml` and `jsonschema`, listed in `rig-spec/requirements.txt`.

## Public Data and Research References To Check Per Task

The roadmap mentions these as candidate public resources. Before shipping code that downloads or packages data, verify the license, access terms, and citation requirements in the relevant task README.

- ATCO2 public/test materials for air-traffic-control audio research.
- UWB-ATCC for air-traffic-control communication research.
- WhisperATC-style baselines for ATC ASR experiments.
- Public FAA or aviation-weather sources for METAR, TAF, NOTAM, and airport data.

## Dependency Policy

- Do not add a dependency to a package manifest until code actually imports it.
- Pin versions when a benchmark result or model card depends on exact behavior.
- Prefer small, standard, maintained libraries over custom one-off implementations.
- Document dataset licenses before adding loader code.
