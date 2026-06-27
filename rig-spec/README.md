# FLAI Rig Spec

This directory incubates the FLAI Rig spec inside `flymind-ai`.

A Rig is a vehicle-specific description of one airframe for simulation and evaluation. It is not flight-control software, and it never commands an aircraft.

## What Is Here

```text
spec/
  rig.schema.json   machine-checkable JSON Schema
  SPEC.md           plain-language walkthrough
rigs/
  cessna-182/       worked reference example with approximate public-source values
  _TEMPLATE/        blank template to copy
validate.py         validates a rig file against the schema
requirements.txt    validator dependencies
```

## Add an Aircraft

1. Read `spec/SPEC.md`.
2. Copy `rigs/_TEMPLATE/rig.yaml` to `rigs/<your-rig-id>/rig.yaml`.
3. Fill in the blanks, using `rigs/cessna-182/rig.yaml` as a guide.
4. Cite public sources for numeric values.
5. Validate locally:

```bash
python3 -m pip install -r rig-spec/requirements.txt
python3 rig-spec/validate.py rig-spec/rigs/<your-rig-id>/rig.yaml
```

Running the validator on `_TEMPLATE/rig.yaml` is expected to fail because the template intentionally contains blanks.

## House Rules

- Units are baked into field names, such as `_kias`, `_ft`, and `_lb`.
- Use public figures, cite sources, and do not paste copyrighted manual text.
- Prefer an honest estimate plus a verification note over false precision.
- Keep the frame `FLU` and describe every `positive_sign` in plain English.
