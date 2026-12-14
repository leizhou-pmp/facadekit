"""Worked example for FacadeKit's general wind-pressure functions.

Run after installing the project:
    python examples/wind_pressure.py
"""

from facadekit.wind import (
    mullion_line_load_kN_per_m,
    net_facade_pressure,
    panel_resultant_force_kN,
    velocity_pressure,
)


def main() -> None:
    reference_pressure = velocity_pressure(wind_speed=40.0)
    net_pressure = net_facade_pressure(
        external_velocity_pressure_pa=reference_pressure,
        external_pressure_coefficient=-0.8,
        internal_pressure_coefficient=0.2,
    )
    panel_force = panel_resultant_force_kN(net_pressure, panel_area_m2=3.6)
    mullion_line_load = mullion_line_load_kN_per_m(
        net_pressure,
        tributary_width_m=1.5,
    )

    print(f"Reference velocity pressure: {reference_pressure:.0f} Pa")
    print(f"Net facade pressure: {net_pressure:.0f} Pa")
    print(f"Panel resultant force: {panel_force:.3f} kN")
    print(f"Mullion line load: {mullion_line_load:.3f} kN/m")


if __name__ == "__main__":
    main()
