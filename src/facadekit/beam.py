"""Elastic beam calculations for basic facade mullion idealisations.

Supported cases:
- Simply supported beam with full-span UDL and/or a midspan point load.
- Cantilever beam with full-span UDL and/or a point load at the free end.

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


@dataclass(frozen=True)
class BeamResult:
    """Results for a symmetric basic beam load case.

    All force values are in newtons (N), moments in newton-metres (N·m),
    deflection and locations in metres (m).
    """

    model: str
    span_m: float
    left_reaction_n: float | None
    right_reaction_n: float | None
    fixed_reaction_n: float | None
    fixed_end_moment_nm: float | None
    max_shear_force_n: float
    max_bending_moment_nm: float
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


def simply_supported_beam(
    span_m: float,
    elastic_modulus_pa: float,
    second_moment_area_m4: float,
    udl_n_per_m: float = 0.0,
    midspan_point_load_n: float = 0.0,
) -> BeamResult:
    """Analyse a simply supported beam under symmetric vertical loading.

    Loads:
        - Full-span uniformly distributed load (N/m).
        - Point load at midspan (N).

    Equations use linear superposition:
        R_left = R_right = (wL + P) / 2
        M_max = wL²/8 + PL/4
        δ_max = 5wL⁴/(384EI) + PL³/(48EI)

    Downward load and deflection are treated as positive magnitudes.
    """
    span = _positive("span_m", span_m)
    modulus = _positive("elastic_modulus_pa", elastic_modulus_pa)
    inertia = _positive("second_moment_area_m4", second_moment_area_m4)
    udl = _non_negative("udl_n_per_m", udl_n_per_m)
    point_load = _non_negative("midspan_point_load_n", midspan_point_load_n)

    reaction = (udl * span + point_load) / 2.0
    max_moment = udl * span**2 / 8.0 + point_load * span / 4.0
    max_deflection = (
        5.0 * udl * span**4 / (384.0 * modulus * inertia)
        + point_load * span**3 / (48.0 * modulus * inertia)
    )

    return BeamResult(
        model="simply_supported",
        span_m=span,
        left_reaction_n=reaction,
        right_reaction_n=reaction,
        fixed_reaction_n=None,
        fixed_end_moment_nm=None,
        max_shear_force_n=reaction,
        max_bending_moment_nm=max_moment,
        max_deflection_m=max_deflection,
        max_deflection_location_m=span / 2.0,
    )


def cantilever_beam(
    span_m: float,
    elastic_modulus_pa: float,
    second_moment_area_m4: float,
    udl_n_per_m: float = 0.0,
    tip_point_load_n: float = 0.0,
) -> BeamResult:
    """Analyse a cantilever under full-span UDL and/or free-end point load.

    Equations use linear superposition:
        V_fixed = wL + P
        M_fixed = wL²/2 + PL
        δ_tip = wL⁴/(8EI) + PL³/(3EI)

    Downward load and deflection are treated as positive magnitudes.
    """
    span = _positive("span_m", span_m)
    modulus = _positive("elastic_modulus_pa", elastic_modulus_pa)
    inertia = _positive("second_moment_area_m4", second_moment_area_m4)
    udl = _non_negative("udl_n_per_m", udl_n_per_m)
    point_load = _non_negative("tip_point_load_n", tip_point_load_n)

    fixed_reaction = udl * span + point_load
    fixed_moment = udl * span**2 / 2.0 + point_load * span
    tip_deflection = (
        udl * span**4 / (8.0 * modulus * inertia)
        + point_load * span**3 / (3.0 * modulus * inertia)
    )

    return BeamResult(
        model="cantilever",
        span_m=span,
        left_reaction_n=None,
        right_reaction_n=None,
        fixed_reaction_n=fixed_reaction,
        fixed_end_moment_nm=fixed_moment,
        max_shear_force_n=fixed_reaction,
        max_bending_moment_nm=fixed_moment,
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
