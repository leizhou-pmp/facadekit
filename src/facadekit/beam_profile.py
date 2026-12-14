"""Analytical Euler-Bernoulli shear, bending moment, and deflection curve sampling."""

from __future__ import annotations

from dataclasses import dataclass

from .beam import _non_negative, _point_position, _positive, _simply_supported_deflection


@dataclass(frozen=True)
class BeamProfile:
    """Sampled shear, bending moment, and deflection diagrams along a beam."""

    x_m: tuple[float, ...]
    shear_n: tuple[float, ...]
    moment_nm: tuple[float, ...]
    deflection_m: tuple[float, ...]


def evaluate_beam_profile(
    model: str,
    span_m: float,
    elastic_modulus_pa: float,
    second_moment_area_m4: float,
    udl_n_per_m: float = 0.0,
    point_load_n: float = 0.0,
    point_load_position_m: float | None = None,
    sample_count: int = 81,
) -> BeamProfile:
    """Evaluate exact Euler-Bernoulli shear, moment, and deflection curves.

    Sign convention:
    - Shear V(x): positive upward to the left of the cut.
    - Moment M(x): positive sagging (tension on bottom); cantilever is negative (hogging).
    - Deflection w(x): positive downward.
    """
    span = _positive("span_m", span_m)
    modulus = _positive("elastic_modulus_pa", elastic_modulus_pa)
    inertia = _positive("second_moment_area_m4", second_moment_area_m4)
    udl = _non_negative("udl_n_per_m", udl_n_per_m)
    point_load = _non_negative("point_load_n", point_load_n)
    count = max(11, int(sample_count))
    normalized = model.strip().lower().replace(" ", "_")
    if normalized not in {"simply_supported", "cantilever"}:
        raise ValueError("model must be 'simply_supported' or 'cantilever'")

    default_pos = span / 2.0 if normalized == "simply_supported" else span
    pos = _point_position(
        "point_load_position_m",
        default_pos if point_load_position_m is None else point_load_position_m,
        span,
    )

    xs: list[float] = [span * i / (count - 1) for i in range(count)]
    # Insert left/right epsilon points around interior point loads for crisp SFD steps.
    if point_load > 0.0 and 0.0 < pos < span:
        eps = span * 1e-6
        xs.extend([max(0.0, pos - eps), pos, min(span, pos + eps)])
        xs = sorted(set(xs))

    shears: list[float] = []
    moments: list[float] = []
    deflections: list[float] = []
    ei = modulus * inertia

    if normalized == "simply_supported":
        r_left = udl * span / 2.0 + point_load * (span - pos) / span
        for x in xs:
            past_load = x > pos
            v_val = r_left - udl * x - (point_load if past_load else 0.0)
            m_val = r_left * x - 0.5 * udl * x**2 - point_load * max(0.0, x - pos)
            w_val = _simply_supported_deflection(x, span, pos, udl, point_load, modulus, inertia)
            shears.append(v_val)
            moments.append(m_val)
            deflections.append(w_val)
    else:
        for x in xs:
            before_load = x < pos
            v_val = udl * (span - x) + (point_load if before_load else 0.0)
            m_val = -0.5 * udl * (span - x) ** 2 - point_load * max(0.0, pos - x)
            w_udl = udl * x**2 * (6.0 * span**2 - 4.0 * span * x + x**2) / (24.0 * ei)
            if x <= pos:
                w_pt = point_load * x**2 * (3.0 * pos - x) / (6.0 * ei)
            else:
                w_pt = point_load * pos**2 * (3.0 * x - pos) / (6.0 * ei)
            shears.append(v_val)
            moments.append(m_val)
            deflections.append(w_udl + w_pt)

    return BeamProfile(
        x_m=tuple(xs),
        shear_n=tuple(shears),
        moment_nm=tuple(moments),
        deflection_m=tuple(deflections),
    )
