#!/usr/bin/env python3
"""
score.py - Scorer for the FLAI `asr-atc` benchmark task.

It compares a prediction file against a reference (gold) file and reports:
  - WER ............ Word Error Rate on the transcript (lower is better)
  - callsign_f1 .... F1 of extracted callsigns
  - command_f1 ..... F1 of extracted commands
  - value_f1 ....... F1 of extracted values
  - entity_micro_f1  micro-averaged F1 across all three entity types

Usage from this directory:
    python score.py --pred sample/pred.json --ref sample/ref.json

Usage from the repository root:
    python benchmarks/asr-atc/score.py \
        --pred benchmarks/asr-atc/sample/pred.json \
        --ref benchmarks/asr-atc/sample/ref.json

Both files are JSON lists of records:
    {"id": "...", "text": "...", "entities": {"callsign": [...], "command": [...], "value": [...]}}

Design goals: no third-party dependencies (pure standard library), and readable
enough that you can see exactly how every number is computed.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from collections import Counter
from pathlib import Path


# -- Text normalization -------------------------------------------------------
# We keep this deliberately simple and transparent for v0.1: lowercase, drop
# punctuation, collapse whitespace. Deeper ATC normalization (spelling out
# numbers, the NATO phonetic alphabet, runway/heading formatting) is a known
# refinement - see README. Keeping it simple means everyone can audit the score.
def normalize(text: str) -> str:
    text = text.lower()
    text = re.sub(r"[^\w\s]", " ", text)   # punctuation -> space
    text = re.sub(r"\s+", " ", text)       # collapse whitespace
    return text.strip()


def tokens(text: str) -> list[str]:
    return normalize(text).split()


# -- Word Error Rate ----------------------------------------------------------
def word_error_rate(reference: str, hypothesis: str) -> float:
    """
    Classic WER = (substitutions + insertions + deletions) / reference_words,
    computed with a Levenshtein edit-distance table over WORDS.
    """
    ref = tokens(reference)
    hyp = tokens(hypothesis)

    if not ref:
        # No reference words: 0 if hypothesis is also empty, else fully wrong.
        return 0.0 if not hyp else 1.0

    # dp[i][j] = edit distance between ref[:i] and hyp[:j]
    dp = [[0] * (len(hyp) + 1) for _ in range(len(ref) + 1)]
    for i in range(len(ref) + 1):
        dp[i][0] = i
    for j in range(len(hyp) + 1):
        dp[0][j] = j
    for i in range(1, len(ref) + 1):
        for j in range(1, len(hyp) + 1):
            cost = 0 if ref[i - 1] == hyp[j - 1] else 1
            dp[i][j] = min(
                dp[i - 1][j] + 1,        # deletion
                dp[i][j - 1] + 1,        # insertion
                dp[i - 1][j - 1] + cost  # match / substitution
            )
    return dp[len(ref)][len(hyp)] / len(ref)


# -- Entity F1 ----------------------------------------------------------------
# Entities are compared as multisets of normalized strings, so duplicates count
# and order doesn't matter. This rewards getting the right set of callsigns /
# commands / values, regardless of sequence.
def prf(pred: list[str], gold: list[str]) -> tuple[float, float, float, int, int, int]:
    """Return (precision, recall, f1, tp, pred_count, gold_count)."""
    pred_c = Counter(normalize(x) for x in pred)
    gold_c = Counter(normalize(x) for x in gold)

    tp = sum((pred_c & gold_c).values())   # multiset intersection
    n_pred = sum(pred_c.values())
    n_gold = sum(gold_c.values())

    precision = tp / n_pred if n_pred else (1.0 if n_gold == 0 else 0.0)
    recall = tp / n_gold if n_gold else (1.0 if n_pred == 0 else 0.0)
    f1 = (2 * precision * recall / (precision + recall)) if (precision + recall) else 0.0
    return precision, recall, f1, tp, n_pred, n_gold


# -- Load & align files -------------------------------------------------------
def load(path: Path) -> dict[str, dict]:
    records = json.loads(Path(path).read_text(encoding="utf-8"))
    by_id = {r["id"]: r for r in records}
    if len(by_id) != len(records):
        raise ValueError(f"{path}: duplicate ids found.")
    return by_id


def score(pred_path: Path, ref_path: Path) -> dict:
    pred = load(pred_path)
    ref = load(ref_path)

    missing = [i for i in ref if i not in pred]
    if missing:
        print(f"warning: {len(missing)} reference id(s) missing from predictions "
              f"(scored as empty): {missing[:5]}{'...' if len(missing) > 5 else ''}",
              file=sys.stderr)

    wers: list[float] = []
    ent_types = ("callsign", "command", "value")
    tp = {t: 0 for t in ent_types}
    np_ = {t: 0 for t in ent_types}
    ng = {t: 0 for t in ent_types}

    for rid, gold_rec in ref.items():
        pred_rec = pred.get(rid, {})

        wers.append(word_error_rate(gold_rec.get("text", ""), pred_rec.get("text", "")))

        gold_ent = gold_rec.get("entities", {})
        pred_ent = pred_rec.get("entities", {})
        for t in ent_types:
            _, _, _, t_tp, t_np, t_ng = prf(pred_ent.get(t, []), gold_ent.get(t, []))
            tp[t] += t_tp
            np_[t] += t_np
            ng[t] += t_ng

    def f1_from_counts(tp_, np_, ng_) -> float:
        p = tp_ / np_ if np_ else (1.0 if ng_ == 0 else 0.0)
        r = tp_ / ng_ if ng_ else (1.0 if np_ == 0 else 0.0)
        return (2 * p * r / (p + r)) if (p + r) else 0.0

    results = {
        "task": "asr-atc",
        "n_clips": len(ref),
        "wer": round(sum(wers) / len(wers), 4) if wers else 0.0,
        "callsign_f1": round(f1_from_counts(tp["callsign"], np_["callsign"], ng["callsign"]), 4),
        "command_f1": round(f1_from_counts(tp["command"], np_["command"], ng["command"]), 4),
        "value_f1": round(f1_from_counts(tp["value"], np_["value"], ng["value"]), 4),
        "entity_micro_f1": round(
            f1_from_counts(sum(tp.values()), sum(np_.values()), sum(ng.values())), 4
        ),
    }
    return results


def main() -> int:
    ap = argparse.ArgumentParser(description="Score an asr-atc submission.")
    ap.add_argument("--pred", required=True, type=Path, help="Predictions JSON.")
    ap.add_argument("--ref", required=True, type=Path, help="Reference (gold) JSON.")
    args = ap.parse_args()

    results = score(args.pred, args.ref)
    print(json.dumps(results, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
