#!/usr/bin/env python3
"""
validate.py - Check that a Rig file matches the FLAI Rig spec.

Usage:
    python validate.py rigs/cessna-182/rig.yaml
    python validate.py rigs/*/rig.yaml
    python rig-spec/validate.py rig-spec/rigs/cessna-182/rig.yaml

It prints a clear PASS/FAIL per file and a human-readable reason on failure.
No deep magic - it just loads the YAML and checks it against spec/rig.schema.json.

Requirements:  pip install pyyaml jsonschema
"""

from __future__ import annotations

import sys
import json
from pathlib import Path

try:
    import yaml
    from jsonschema import Draft202012Validator
except ImportError:
    print("Missing dependencies. Run:  pip install pyyaml jsonschema")
    sys.exit(2)

SCHEMA_PATH = Path(__file__).parent / "spec" / "rig.schema.json"


def load_schema() -> dict:
    with open(SCHEMA_PATH, "r", encoding="utf-8") as f:
        return json.load(f)


def validate_file(path: Path, validator: Draft202012Validator) -> bool:
    """Validate one rig file. Returns True if it passes."""
    try:
        with open(path, "r", encoding="utf-8") as f:
            data = yaml.safe_load(f)
    except yaml.YAMLError as e:
        print(f"FAIL  {path}")
        print(f"      Could not parse YAML: {e}")
        return False

    # Collect all errors so the contributor sees everything at once, not one at a time.
    errors = sorted(validator.iter_errors(data), key=lambda e: list(e.path))
    if not errors:
        print(f"PASS  {path}")
        return True

    print(f"FAIL  {path}")
    for err in errors:
        where = " -> ".join(str(p) for p in err.path) or "(top level)"
        print(f"      at {where}: {err.message}")
    return False


def main(argv: list[str]) -> int:
    if not argv:
        print(__doc__)
        return 2

    validator = Draft202012Validator(load_schema())

    paths: list[Path] = []
    for arg in argv:
        paths.extend(Path().glob(arg) if any(c in arg for c in "*?[") else [Path(arg)])

    if not paths:
        print("No files matched.")
        return 2

    all_ok = all(validate_file(p, validator) for p in paths)
    print()
    print("All rigs valid." if all_ok else "Some rigs failed - see messages above.")
    return 0 if all_ok else 1


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
