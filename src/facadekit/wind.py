"""Wind-pressure calculations for facade engineering.

The functions in this module implement general mechanics relationships.
They do not determine code-specific wind speeds or pressure coefficients.
"""

from math import isfinite


def _finite_real(name: str, value: float) -> float:
    """Validate and return a finite real-valued input."""
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise TypeError(f"{name} must be a real number")
    if not isfinite(value):
        raise ValueError(f"{name} must be finite")
    return float(value)


def velocity_pressure(
    wind_speed: float,
    air_density: float = 1.225,
) -> float:
    """Calculate velocity pressure using q = 0.5 * rho * V**2.

    Args:
        wind_speed: Wind speed in metres per second (m/s). Must be non-negative.
        air_density: Air density in kilograms per cubic metre (kg/m³).
            Defaults to 1.225 kg/m³ and must be positive.

    Returns:
        Velocity pressure in pascals (Pa).

    Notes:
        This function does not calculate code design wind speed, terrain or
        height multipliers, aerodynamic pressure coefficients, internal
        pressure, or net facade design pressure.
    """
    speed = _finite_real("wind_speed", wind_speed)
    density = _finite_real("air_density", air_density)

    if speed < 0:
        raise ValueError("wind_speed must be greater than or equal to zero")
    if density <= 0:
        raise ValueError("air_density must be greater than zero")

    return 0.5 * density * speed**2


def net_facade_pressure(
    external_velocity_pressure_pa: float,
    external_pressure_coefficient: float,
    internal_velocity_pressure_pa: float | None = None,
    internal_pressure_coefficient: float = 0.0,
) -> float:
    """Calculate net facade pressure from external and internal components.

    The relationship is:

        p_net = q_external * Cpe - q_internal * Cpi

    Args:
        external_velocity_pressure_pa: External reference velocity pressure (Pa).
            Must be non-negative.
        external_pressure_coefficient: External pressure coefficient Cpe.
        internal_velocity_pressure_pa: Internal reference velocity pressure (Pa).
            Defaults to the external velocity pressure. Must be non-negative.
        internal_pressure_coefficient: Internal pressure coefficient Cpi.

    Returns:
        Signed net pressure in pascals (Pa). Positive values act inward on the
        facade; negative values represent suction acting outward.

    Notes:
        The caller is responsible for selecting appropriate pressure
        coefficients and reference pressures from the governing design basis.
        This function does not calculate those values or establish code compliance.
    """
    q_external = _finite_real(
        "external_velocity_pressure_pa", external_velocity_pressure_pa
    )
    cpe = _finite_real("external_pressure_coefficient", external_pressure_coefficient)
    q_internal_value = (
        external_velocity_pressure_pa
        if internal_velocity_pressure_pa is None
        else internal_velocity_pressure_pa
    )
    q_internal = _finite_real("internal_velocity_pressure_pa", q_internal_value)
    cpi = _finite_real("internal_pressure_coefficient", internal_pressure_coefficient)

    if q_external < 0:
        raise ValueError("external_velocity_pressure_pa must be non-negative")
    if q_internal < 0:
        raise ValueError("internal_velocity_pressure_pa must be non-negative")

    return q_external * cpe - q_internal * cpi


def panel_resultant_force_kN(
    net_pressure_pa: float,
    panel_area_m2: float,
) -> float:
    """Calculate the signed resultant force on a panel in kilonewtons (kN).

    Uses F = p * A. Pressure is supplied in Pa and area in m².
    Positive force follows the inward-positive convention of net_facade_pressure.
    """
    pressure = _finite_real("net_pressure_pa", net_pressure_pa)
    area = _finite_real("panel_area_m2", panel_area_m2)
    if area <= 0:
        raise ValueError("panel_area_m2 must be greater than zero")
    return pressure * area / 1_000.0


def mullion_line_load_kN_per_m(
    net_pressure_pa: float,
    tributary_width_m: float,
) -> float:
    """Convert uniform facade pressure to a mullion line load (kN/m).

    Uses w = p * b, where p is in Pa and tributary width b is in metres.
    The output is divided by 1,000 to convert N/m to kN/m.
    """
    pressure = _finite_real("net_pressure_pa", net_pressure_pa)
    width = _finite_real("tributary_width_m", tributary_width_m)
    if width <= 0:
        raise ValueError("tributary_width_m must be greater than zero")
    return pressure * width / 1_000.0
