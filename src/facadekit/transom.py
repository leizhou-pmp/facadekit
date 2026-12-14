"""Transom calculations based on a simply supported elastic beam model."""
from dataclasses import dataclass
from math import isfinite

from facadekit.beam import (
    BeamResult,
    BendingStressCheck,
    DeflectionCheck,
    check_bending_stress,
    check_deflection,
    simply_supported_beam,
)


@dataclass(frozen=True)
class TransomResult:
    """Demand magnitudes and signed pressure-to-line-load information."""

    net_pressure_pa: float
    tributary_height_m: float
    line_load_n_per_m: float
    load_direction: str
    beam: BeamResult
    bending_stress: BendingStressCheck
    deflection: DeflectionCheck


def _positive(name: str, value: float) -> float:
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise TypeError(f"{name} must be a real number")
    if not isfinite(value):
        raise ValueError(f"{name} must be finite")
    if value <= 0:
        raise ValueError(f"{name} must be greater than zero")
    return float(value)


def _finite(name: str, value: float) -> float:
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise TypeError(f"{name} must be a real number")
    if not isfinite(value):
        raise ValueError(f"{name} must be finite")
    return float(value)


def transom_analysis(
    span_m: float,
    elastic_modulus_pa: float,
    second_moment_area_m4: float,
    section_modulus_m3: float,
    net_pressure_pa: float,
    tributary_height_m: float,
    span_to_deflection_limit: float = 250.0,
    allowable_bending_stress_mpa: float | None = None,
) -> TransomResult:
    """Analyse a simply supported transom under pressure-derived UDL.

    The line load is p * h (N/m), where p is in Pa and h is in m. Positive
    pressure is inward and negative pressure outward. The beam response,
    stress, and deflection are returned as absolute demand magnitudes.
    """
    span = _positive("span_m", span_m)
    modulus = _positive("elastic_modulus_pa", elastic_modulus_pa)
    inertia = _positive("second_moment_area_m4", second_moment_area_m4)
    section_modulus = _positive("section_modulus_m3", section_modulus_m3)
    pressure = _finite("net_pressure_pa", net_pressure_pa)
    height = _positive("tributary_height_m", tributary_height_m)
    limit = _positive("span_to_deflection_limit", span_to_deflection_limit)
    line_load = pressure * height
    direction = "inward" if line_load >= 0.0 else "outward"

    beam = simply_supported_beam(
        span_m=span,
        elastic_modulus_pa=modulus,
        second_moment_area_m4=inertia,
        udl_n_per_m=abs(line_load),
    )
    stress = check_bending_stress(
        beam,
        section_modulus_m3=section_modulus,
        allowable_bending_stress_mpa=allowable_bending_stress_mpa,
    )
    deflection = check_deflection(beam, span_to_deflection_limit=limit)
    return TransomResult(
        net_pressure_pa=pressure,
        tributary_height_m=height,
        line_load_n_per_m=line_load,
        load_direction=direction,
        beam=beam,
        bending_stress=stress,
        deflection=deflection,
    )
