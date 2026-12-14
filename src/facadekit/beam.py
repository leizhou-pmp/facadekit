"""Elastic beam calculations for basic facade mullion idealisations.

Supported cases:
- Simply supported beam with full-span UDL and one point load at any position.
- Cantilever beam with full-span UDL and one point load along the cantilever.

Loads are non-negative magnitudes in the downward direction. Results are
reported as magnitudes (support reactions upward; deflection downward).
The model assumes a prismatic, linearly elastic Euler-Bernoulli beam.
"""

from dataclasses import dataclass
from math import isfinite


def _finite_real(name: str, value: float) -> float:
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise TypeError(f"{name} must be a real number")
    if not isfinite(value):
        raise ValueError(f"{name} must be finite")
    return float(value)


def _positive(name: str, value: float) -> float:
    result = _finite_real(name, value)
    if result <= 0:
        raise ValueError(f"{name} must be greater than zero")
    return result


def _non_negative(name: str, value: float) -> float:
    result = _finite_real(name, value)
    if result < 0:
        raise ValueError(f"{name} must be greater than or equal to zero")
    return result


def _point_position(name: str, value: float, span: float) -> float:
    position = _finite_real(name, value)
    if not 0.0 <= position <= span:
        raise ValueError(f"{name} must be between zero and span_m")
    return position


@dataclass(frozen=True)
class BeamResult:
    """Results for an elastic beam load case.

    Forces are in newtons (N), moments in newton-metres (N·m), and
    deflections and locations in metres (m).
    """

    model: str
    span_m: float
    left_reaction_n: float | None
    right_reaction_n: float | None
    fixed_reaction_n: float | None
    fixed_end_moment_nm: float | None
    max_shear_force_n: float
    max_bending_moment_nm: float
    max_bending_moment_location_m: float
    max_deflection_m: float
    max_deflection_location_m: float


@dataclass(frozen=True)
class BendingStressCheck:
    """Elastic bending stress result; stress values are in MPa."""

    bending_stress_mpa: float
    allowable_stress_mpa: float | None
    passes: bool | None


@dataclass(frozen=True)
class DeflectionCheck:
    """Deflection result and span-to-deflection limit comparison."""

    deflection_m: float
    allowable_deflection_m: float
    actual_span_to_deflection_ratio: float | None
    required_span_to_deflection_ratio: float
    passes: bool


def _simply_supported_deflection(
    x: float,
    span: float,
    point_position: float,
    udl: float,
    point_load: float,
    elastic_modulus: float,
    inertia: float,
) -> float:
    """Downward deflection at x under full UDL and one point load."""
    value = (
        udl * x * (span**3 - 2.0 * span * x**2 + x**3)
        / (24.0 * elastic_modulus * inertia)
    )
    a = point_position
    b = span - a
    if x <= a:
        value += (
            point_load * b * x * (span**2 - b**2 - x**2)
            / (6.0 * span * elastic_modulus * inertia)
        )
    else:
        remaining = span - x
        value += (
            point_load * a * remaining * (span**2 - a**2 - remaining**2)
            / (6.0 * span * elastic_modulus * inertia)
        )
    return value


def _simply_supported_slope(
    x: float,
    span: float,
    point_position: float,
    udl: float,
    point_load: float,
    elastic_modulus: float,
    inertia: float,
) -> float:
    """Derivative of downward deflection with respect to x."""
    value = (
        udl * (span**3 - 6.0 * span * x**2 + 4.0 * x**3)
        / (24.0 * elastic_modulus * inertia)
    )
    a = point_position
    b = span - a
    if x <= a:
        value += (
            point_load * b * (span**2 - b**2 - 3.0 * x**2)
            / (6.0 * span * elastic_modulus * inertia)
        )
    else:
        remaining = span - x
        value -= (
            point_load * a * (span**2 - a**2 - 3.0 * remaining**2)
            / (6.0 * span * elastic_modulus * inertia)
        )
    return value


def simply_supported_beam(
    span_m: float,
    elastic_modulus_pa: float,
    second_moment_area_m4: float,
    udl_n_per_m: float = 0.0,
    midspan_point_load_n: float = 0.0,
    point_load_position_m: float | None = None,
) -> BeamResult:
    """Analyse a simply supported beam under a full-span UDL and one point load.

    Args:
        span_m: Support-to-support span (m).
        elastic_modulus_pa: Young's modulus (Pa).
        second_moment_area_m4: Second moment of area about the bending axis (m⁴).
        udl_n_per_m: Full-span downward UDL (N/m).
        midspan_point_load_n: Downward point-load magnitude (N). The legacy
            parameter name is retained for compatibility; when
            point_load_position_m is provided, the load acts at that position.
        point_load_position_m: Distance from the left support (m). Defaults
            to span_m / 2 for backward compatibility. The allowed range is
            zero to span_m inclusive.

    Returns:
        BeamResult with reactions, maximum internal shear and sagging moment,
        and the maximum downward deflection and its location.

    The point-load deflection is evaluated from the piecewise Euler-Bernoulli
    solution. The maximum deflection location is found by bisection on the
    slope, which is monotonic for the supported downward loading patterns.
    """
    span = _positive("span_m", span_m)
    modulus = _positive("elastic_modulus_pa", elastic_modulus_pa)
    inertia = _positive("second_moment_area_m4", second_moment_area_m4)
    udl = _non_negative("udl_n_per_m", udl_n_per_m)
    point_load = _non_negative("midspan_point_load_n", midspan_point_load_n)
    position_value = span / 2.0 if point_load_position_m is None else point_load_position_m
    position = _point_position("point_load_position_m", position_value, span)

    left_reaction = udl * span / 2.0 + point_load * (span - position) / span
    right_reaction = udl * span / 2.0 + point_load * position / span

    def moment_at(x: float) -> float:
        return (
            left_reaction * x
            - udl * x**2 / 2.0
            - point_load * max(0.0, x - position)
        )

    moment_candidates = [0.0, position, span]
    if udl > 0.0:
        before_load_root = left_reaction / udl
        after_load_root = (left_reaction - point_load) / udl
        if 0.0 <= before_load_root <= position:
            moment_candidates.append(before_load_root)
        if position <= after_load_root <= span:
            moment_candidates.append(after_load_root)

    moment_location = max(moment_candidates, key=moment_at)
    maximum_moment = moment_at(moment_location)

    shear_candidates: list[float] = []
    if position > 0.0:
        shear_candidates.extend(
            [left_reaction, left_reaction - udl * position]
        )
    if position < span:
        shear_candidates.extend(
            [
                left_reaction - udl * position - point_load,
                left_reaction - udl * span - point_load,
            ]
        )
    maximum_shear = max((abs(value) for value in shear_candidates), default=0.0)

    slope_at_left = _simply_supported_slope(
        0.0, span, position, udl, point_load, modulus, inertia
    )
    slope_at_right = _simply_supported_slope(
        span, span, position, udl, point_load, modulus, inertia
    )
    if slope_at_left <= 0.0 or slope_at_right >= 0.0:
        deflection_location = 0.0
        maximum_deflection = 0.0
    else:
        lower = 0.0
        upper = span
        for _ in range(80):
            middle = (lower + upper) / 2.0
            slope = _simply_supported_slope(
                middle, span, position, udl, point_load, modulus, inertia
            )
            if slope > 0.0:
                lower = middle
            else:
                upper = middle
        deflection_location = (lower + upper) / 2.0
        maximum_deflection = _simply_supported_deflection(
            deflection_location,
            span,
            position,
            udl,
            point_load,
            modulus,
            inertia,
        )

    return BeamResult(
        model="simply_supported",
        span_m=span,
        left_reaction_n=left_reaction,
        right_reaction_n=right_reaction,
        fixed_reaction_n=None,
        fixed_end_moment_nm=None,
        max_shear_force_n=maximum_shear,
        max_bending_moment_nm=maximum_moment,
        max_bending_moment_location_m=moment_location,
        max_deflection_m=maximum_deflection,
        max_deflection_location_m=deflection_location,
    )


def cantilever_beam(
    span_m: float,
    elastic_modulus_pa: float,
    second_moment_area_m4: float,
    udl_n_per_m: float = 0.0,
    tip_point_load_n: float = 0.0,
    point_load_position_m: float | None = None,
) -> BeamResult:
    """Analyse a cantilever under full-span UDL and one point load.

    Args:
        span_m: Fixed-support-to-free-end length (m).
        elastic_modulus_pa: Young's modulus (Pa).
        second_moment_area_m4: Second moment of area about the bending axis (m⁴).
        udl_n_per_m: Full-span downward UDL (N/m).
        tip_point_load_n: Downward point-load magnitude (N). The legacy
            parameter name is retained; when point_load_position_m is
            provided, the load acts at that distance from the fixed support.
        point_load_position_m: Distance from fixed support (m). Defaults to
            span_m, preserving the previous free-end point-load behaviour.

    Returns:
        BeamResult with fixed reaction, fixed-end moment, maximum internal
        shear and moment, and free-end deflection.
    """
    span = _positive("span_m", span_m)
    modulus = _positive("elastic_modulus_pa", elastic_modulus_pa)
    inertia = _positive("second_moment_area_m4", second_moment_area_m4)
    udl = _non_negative("udl_n_per_m", udl_n_per_m)
    point_load = _non_negative("tip_point_load_n", tip_point_load_n)
    position_value = span if point_load_position_m is None else point_load_position_m
    position = _point_position("point_load_position_m", position_value, span)

    fixed_reaction = udl * span + point_load
    fixed_moment = udl * span**2 / 2.0 + point_load * position
    internal_point_shear = point_load if position > 0.0 else 0.0
    maximum_shear = udl * span + internal_point_shear
    tip_deflection = (
        udl * span**4 / (8.0 * modulus * inertia)
        + point_load * position**2 * (3.0 * span - position)
        / (6.0 * modulus * inertia)
    )

    return BeamResult(
        model="cantilever",
        span_m=span,
        left_reaction_n=None,
        right_reaction_n=None,
        fixed_reaction_n=fixed_reaction,
        fixed_end_moment_nm=fixed_moment,
        max_shear_force_n=maximum_shear,
        max_bending_moment_nm=fixed_moment,
        max_bending_moment_location_m=0.0,
        max_deflection_m=tip_deflection,
        max_deflection_location_m=span,
    )


def check_bending_stress(
    beam_result: BeamResult,
    section_modulus_m3: float,
    allowable_bending_stress_mpa: float | None = None,
) -> BendingStressCheck:
    """Calculate elastic extreme-fibre bending stress and optional limit check.

    Uses σ = M/S. The supplied allowable stress must be selected by the
    engineer for the relevant alloy, temper, section, load duration, and
    governing design basis; this function does not derive material capacity.
    """
    if not isinstance(beam_result, BeamResult):
        raise TypeError("beam_result must be a BeamResult")
    section_modulus = _positive("section_modulus_m3", section_modulus_m3)
    stress_mpa = beam_result.max_bending_moment_nm / section_modulus / 1_000_000.0

    if allowable_bending_stress_mpa is None:
        return BendingStressCheck(
            bending_stress_mpa=stress_mpa,
            allowable_stress_mpa=None,
            passes=None,
        )

    allowable = _positive(
        "allowable_bending_stress_mpa", allowable_bending_stress_mpa
    )
    return BendingStressCheck(
        bending_stress_mpa=stress_mpa,
        allowable_stress_mpa=allowable,
        passes=stress_mpa <= allowable,
    )


def check_deflection(
    beam_result: BeamResult,
    span_to_deflection_limit: float = 250.0,
) -> DeflectionCheck:
    """Compare maximum deflection with a user-selected span/ratio limit.

    For example, a limit of 250 represents L/250. The appropriate limit is
    project- and component-specific and must be selected by the engineer.
    """
    if not isinstance(beam_result, BeamResult):
        raise TypeError("beam_result must be a BeamResult")
    ratio = _positive("span_to_deflection_limit", span_to_deflection_limit)
    allowable = beam_result.span_m / ratio
    actual_ratio = (
        None
        if beam_result.max_deflection_m == 0
        else beam_result.span_m / beam_result.max_deflection_m
    )
    return DeflectionCheck(
        deflection_m=beam_result.max_deflection_m,
        allowable_deflection_m=allowable,
        actual_span_to_deflection_ratio=actual_ratio,
        required_span_to_deflection_ratio=ratio,
        passes=beam_result.max_deflection_m <= allowable,
    )
