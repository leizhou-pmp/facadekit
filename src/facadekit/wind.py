"""Basic wind-related calculations.

This module contains general physical relationships only. It is not a code
implementation for determining design wind actions.
"""

from math import isfinite


def velocity_pressure(
    wind_speed: float,
    air_density: float = 1.225,
) -> float:
    """Calculate velocity pressure using q = 0.5 * rho * V**2.

    Args:
        wind_speed: Wind speed in metres per second (m/s). Must be non-negative.
        air_density: Air density in kilograms per cubic metre (kg/m³).
            Defaults to 1.225 kg/m³.

    Returns:
        Velocity pressure in pascals (Pa).

    Raises:
        TypeError: If an input is not a real number or is a boolean.
        ValueError: If an input is non-finite, wind speed is negative,
            or air density is not positive.

    Notes:
        This function does not calculate code design wind speed, terrain or
        height multipliers, aerodynamic pressure coefficients, internal
        pressure, or net facade design pressure.
    """
    for name, value in (("wind_speed", wind_speed), ("air_density", air_density)):
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            raise TypeError(f"{name} must be a real number")
        if not isfinite(value):
            raise ValueError(f"{name} must be finite")

    if wind_speed < 0:
        raise ValueError("wind_speed must be greater than or equal to zero")
    if air_density <= 0:
        raise ValueError("air_density must be greater than zero")

    return 0.5 * air_density * wind_speed**2
