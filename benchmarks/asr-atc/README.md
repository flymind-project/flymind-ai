# asr-atc

`asr-atc` is a starter FLAI benchmark task for transcribing air-traffic-control audio and extracting structured intent:

- `callsign`
- `command`
- `value`

This directory currently contains a tiny sample and deterministic scorer. It is not yet a full public leaderboard or official dataset release.

Public, openly licensed audio only. No proprietary cockpit, tower, or operator recordings should live here. Submissions should be results, not raw data.

## Files

```text
task.yaml          task definition and submission shape
score.py           scorer using only the Python standard library
sample/ref.json    tiny gold reference so the scorer runs out of the box
sample/pred.json   example prediction with deliberate errors
```

## Try It

From the repository root:

```bash
python3 benchmarks/asr-atc/score.py \
  --pred benchmarks/asr-atc/sample/pred.json \
  --ref benchmarks/asr-atc/sample/ref.json
```

Expected output:

```json
{
  "task": "asr-atc",
  "n_clips": 3,
  "wer": 0.089,
  "callsign_f1": 1.0,
  "command_f1": 1.0,
  "value_f1": 0.75,
  "entity_micro_f1": 0.9
}
```

## Submission Shape

A prediction file is a JSON list, one record per clip:

```json
[
  {
    "id": "test-001",
    "text": "your transcript here",
    "entities": {
      "callsign": ["..."],
      "command": ["..."],
      "value": ["..."]
    }
  }
]
```

Future leaderboard submissions should include results plus a model card: model, preprocessing, hardware, metrics, versions, seeds, and one-command reproduction.

## How Scoring Works

- `wer`: standard word edit distance after simple normalization: lowercase, drop punctuation, collapse whitespace.
- `callsign_f1`, `command_f1`, `value_f1`: entity F1 by normalized multiset match.
- `entity_micro_f1`: micro-averaged entity F1 across all entity types.

The v0.1 normalization is deliberately simple so reviewers can audit it. Future issues can add ATC-aware number normalization, phonetic alphabet handling, and better callsign context.

## Candidate Public Resources

Candidate datasets and baselines are listed in [../../docs/REFERENCE_RESOURCES.md](../../docs/REFERENCE_RESOURCES.md). Verify license and access terms before adding loader code or benchmark splits.
