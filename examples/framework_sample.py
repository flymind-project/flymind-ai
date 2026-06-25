"""Minimal Flymind framework sample.

This example sketches the open-layer boundary: a vehicle rig interface, a
scenario definition, and a simulation-first evaluation loop.
"""

from dataclasses import dataclass
from typing import Protocol


@dataclass(frozen=True)
class AircraftState:
    altitude_ft: float
    airspeed_kt: float
    heading_deg: float


@dataclass(frozen=True)
class Scenario:
    name: str
    target_altitude_ft: float
    target_heading_deg: float


class FixedWingRig(Protocol):
    def read_state(self) -> AircraftState:
        """Return the current aircraft state."""

    def command(self, target_altitude_ft: float, target_heading_deg: float) -> None:
        """Send high-level guidance commands to the vehicle abstraction."""


class SimulatedRig:
    def __init__(self) -> None:
        self._state = AircraftState(
            altitude_ft=4_500.0,
            airspeed_kt=92.0,
            heading_deg=265.0,
        )

    def read_state(self) -> AircraftState:
        return self._state

    def command(self, target_altitude_ft: float, target_heading_deg: float) -> None:
        self._state = AircraftState(
            altitude_ft=target_altitude_ft,
            airspeed_kt=self._state.airspeed_kt,
            heading_deg=target_heading_deg,
        )


def evaluate_scenario(rig: FixedWingRig, scenario: Scenario) -> bool:
    rig.command(
        target_altitude_ft=scenario.target_altitude_ft,
        target_heading_deg=scenario.target_heading_deg,
    )
    state = rig.read_state()
    altitude_error = abs(state.altitude_ft - scenario.target_altitude_ft)
    heading_error = abs(state.heading_deg - scenario.target_heading_deg)
    return altitude_error <= 100.0 and heading_error <= 5.0


if __name__ == "__main__":
    sample_scenario = Scenario(
        name="hold-course-after-disturbance",
        target_altitude_ft=5_000.0,
        target_heading_deg=270.0,
    )
    passed = evaluate_scenario(SimulatedRig(), sample_scenario)
    print(f"{sample_scenario.name}: {'PASS' if passed else 'FAIL'}")
