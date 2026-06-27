# The FLAI Rig Spec (v0.1)

A Rig describes one aircraft for FLAI simulation and evaluation workflows. Adding a new aircraft should be a structured configuration exercise, not a custom software project.

You do not need to be a programmer to write a Rig. If you know an airframe, you can fill in the fields and cite public sources. A maintainer can help with schema details.

Everything here is advise-only and for simulation/configuration. A Rig never commands an aircraft.

## Mental Model

```text
closed production layer
        reads
rig.yaml for one airframe
        supports
simulation, benchmark, and safety-evaluation tooling
```

A Rig has five parts. Identity, frame, controls, envelope, and instruments are required. Sensors and sources are optional in the schema but strongly recommended.

## 1. Identity

Who this aircraft is.

- `id`: lowercase, hyphenated, unique. Pattern: `make-model[-variant]`, for example `cessna-182`.
- `make`, `model`, optional `variant`.
- `category`: `fixed-wing-single`, `fixed-wing-twin`, `rotorcraft`, `powered-lift`, or `other`.

## 2. Frame

One line, always the same: `frame: FLU`.

FLU means Forward-Left-Up, measured from the pilot's seat:

- `+X` points out the nose.
- `+Y` points out the left wing.
- `+Z` points up.

Every sensor mount and every control sign convention is read in this frame.

## 3. Controls

How each control surface moves. For each of `aileron`, `elevator`, and `rudder`:

- `actuation`: `cable`, `pushrod`, `fly-by-wire`, `servo-augmented`, or `other`.
- `deflection_deg`: travel limits `[min, max]` in degrees.
- `positive_sign`: plain English for what a positive deflection means, for example `positive = nose up`.

Plus:

- `throttle`: `lever` or `fadec-single-lever`, with normalized `range: [0.0, 1.0]`.
- `flaps`: optional selectable detents in degrees, for example `[0, 10, 20, 30]`.

If exact control deflections are not publicly available, use the best public estimate and add a note such as `approximate, verify against maintenance manual`.

## 4. Envelope

Key speeds and weights. Units are in the field names:

- Speeds in knots indicated airspeed: `vs0_kias`, `vs1_kias`, `vno_kias`, `vne_kias`, `va_kias`.
- `service_ceiling_ft`, `max_gross_weight_lb`, `empty_weight_lb`, `useful_load_lb`, `fuel_capacity_gal`.

Always verify against public POH/TCDS information for the specific serial and year. Values differ between variants. `Va` is often weight-dependent; note the reference weight when known.

## 5. Instruments

What the panel looks like, so the vision layer knows whether it is reading round gauges or glass.

- `panel`: `six-pack`, `glass`, or `mixed`.
- `glass_system`: name the display if glass or mixed.
- `gauges`: a list of `{name, kind}` where `kind` is `analog-round`, `digital-readout`, `tape`, or `dial`.

## Sensors and Sources

- `sensors`: what the node can see on this airframe. For a non-invasive carry-on node this may be only cabin cameras.
- `sources`: where the numbers came from. Cite sources. Use figures and write original descriptions; do not paste copyrighted manual text.

## How to Write One

1. Copy `rigs/_TEMPLATE/rig.yaml`.
2. Fill in the blanks.
3. Read `rigs/cessna-182/rig.yaml` for a worked example.
4. Validate: `python3 rig-spec/validate.py rig-spec/rigs/<your-rig>/rig.yaml`.
5. Open a PR.
