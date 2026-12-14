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





@dataclass(frozen=True)
class BeamPointLoad:
    """A downward point load within one continuous-beam span."""

    position_m: float
    magnitude_n: float

    def __post_init__(self) -> None:
        _non_negative("position_m", self.position_m)
        _non_negative("magnitude_n", self.magnitude_n)


@dataclass(frozen=True)
class BeamDistributedLoad:
    """A downward uniform distributed load over part or all of one span."""
    start_m: float
    end_m: float
    magnitude_n_per_m: float

    def __post_init__(self) -> None:
        _non_negative("start_m", self.start_m)
        end = _non_negative("end_m", self.end_m)
        _non_negative("magnitude_n_per_m", self.magnitude_n_per_m)
        if end <= self.start_m:
            raise ValueError("end_m must be greater than start_m")


@dataclass(frozen=True)
class ContinuousSpanResult:
    """Analysis result for one span of a continuous beam.

    The bending moment retains its sign (positive sagging, negative hogging).
    `max_deflection_m` is an absolute magnitude; the signed value is also
    provided so uplift/downward direction is not lost.
    """

    span_m: float
    left_end_moment_nm: float
    right_end_moment_nm: float
    max_shear_force_n: float
    max_bending_moment_nm: float
    max_bending_moment_location_m: float
    max_deflection_m: float
    max_deflection_signed_m: float
    max_deflection_location_m: float


@dataclass(frozen=True)
class ContinuousBeamResult:
    """Results for a multi-span beam with vertical supports at every node."""

    support_reactions_n: tuple[float, ...]
    support_rotations_rad: tuple[float, ...]
    spans: tuple[ContinuousSpanResult, ...]
    total_applied_load_n: float


def _distributed_load_consistent_components(
    span_m: float,
    load: BeamDistributedLoad,
) -> tuple[float, float, float, float]:
    """Exact consistent nodal load components for a partial uniform load."""
    a, b = load.start_m / span_m, load.end_m / span_m

    def integrals(r: float) -> tuple[float, float, float, float]:
        return (
            r - r**3 + 0.5 * r**4,
            0.5 * r**2 - (2.0 / 3.0) * r**3 + 0.25 * r**4,
            r**3 - 0.5 * r**4,
            -(1.0 / 3.0) * r**3 + 0.25 * r**4,
        )

    left, right = integrals(a), integrals(b)
    d = tuple(y - x for x, y in zip(left, right, strict=True))
    q = load.magnitude_n_per_m
    return (-q * span_m * d[0], -q * span_m**2 * d[1],
            -q * span_m * d[2], -q * span_m**2 * d[3])


def _solve_linear_system(matrix: list[list[float]], rhs: list[float]) -> list[float]:
    """Solve a small dense system using Gaussian elimination with pivoting."""
    size = len(rhs)
    augmented = [row[:] + [rhs_value] for row, rhs_value in zip(matrix, rhs, strict=True)]
    scale = max((abs(value) for row in matrix for value in row), default=0.0)
    if scale == 0.0:
        raise ValueError("continuous beam stiffness matrix is singular")

    for column in range(size):
        pivot_row = max(
            range(column, size),
            key=lambda row_index: abs(augmented[row_index][column]),
        )
        if abs(augmented[pivot_row][column]) <= scale * 1e-12:
            raise ValueError("continuous beam stiffness matrix is singular")
        augmented[column], augmented[pivot_row] = (
            augmented[pivot_row],
            augmented[column],
        )
        pivot = augmented[column][column]
        for entry in range(column, size + 1):
            augmented[column][entry] /= pivot
        for row_index in range(size):
            if row_index == column:
                continue
            factor = augmented[row_index][column]
            for entry in range(column, size + 1):
                augmented[row_index][entry] -= factor * augmented[column][entry]

    return [augmented[index][size] for index in range(size)]


def continuous_beam(
    span_lengths_m: list[float] | tuple[float, ...],
    elastic_modulus_pa: float,
    second_moment_area_m4: float,
    udl_n_per_m: float | list[float] | tuple[float, ...] = 0.0,
    point_loads_by_span: (
        list[list[BeamPointLoad]]
        | tuple[tuple[BeamPointLoad, ...], ...]
        | None
    ) = None,
    distributed_loads_by_span: (
        list[list[BeamDistributedLoad]]
        | tuple[tuple[BeamDistributedLoad, ...], ...]
        | None
    ) = None,
) -> ContinuousBeamResult:
    """Analyse a prismatic multi-span continuous beam with simple vertical supports.

    Every span is connected continuously to the next at a common support.
    Vertical displacement is restrained at every support; rotations are free
    and continuous. The same E and I are used for all spans.

    Args:
        span_lengths_m: Two or more positive span lengths (m).
        elastic_modulus_pa: Constant elastic modulus E (Pa).
        second_moment_area_m4: Constant second moment of area I (m⁴).
        udl_n_per_m: Full-span downward UDL. May be one scalar used for every
            span, or one non-negative value per span (N/m).
        point_loads_by_span: Optional sequence with one sequence per span.
            Each item is a BeamPointLoad whose position is measured from the
            left end of its span and whose magnitude is a downward load (N).
            Any number of point loads may be supplied per span.
        distributed_loads_by_span: Optional sequence with one sequence per
            span. Each BeamDistributedLoad defines a uniform downward load
            over a partial or full span. Loads are additive and may overlap.

    Returns:
        Support reactions (positive upward), support rotations (radians), and
        per-span maximum shear, signed peak bending moment, and peak
        deflection. Positive bending is sagging; negative bending is hogging.

    Notes:
        This is an Euler-Bernoulli direct-stiffness solution for prismatic
        spans, constant EI, rigid continuity at supports, and vertical
        support restraints at every node. It does not model support settlement,
        rotational springs, overhangs, variable EI, or member design resistance.
    """
    from collections.abc import Sequence

    if not isinstance(span_lengths_m, Sequence) or isinstance(span_lengths_m, (str, bytes)):
        raise TypeError("span_lengths_m must be a sequence of span lengths")
    if len(span_lengths_m) < 2:
        raise ValueError("continuous_beam requires at least two spans")

    lengths = [
        _positive(f"span_lengths_m[{index}]", value)
        for index, value in enumerate(span_lengths_m)
    ]
    modulus = _positive("elastic_modulus_pa", elastic_modulus_pa)
    inertia = _positive("second_moment_area_m4", second_moment_area_m4)
    span_count = len(lengths)
    node_count = span_count + 1
    ei = modulus * inertia

    if isinstance(udl_n_per_m, (int, float)) and not isinstance(udl_n_per_m, bool):
        udl_values = [_non_negative("udl_n_per_m", udl_n_per_m)] * span_count
    else:
        if not isinstance(udl_n_per_m, Sequence) or isinstance(udl_n_per_m, (str, bytes)):
            raise TypeError("udl_n_per_m must be a number or a sequence of values")
        if len(udl_n_per_m) != span_count:
            raise ValueError("udl_n_per_m must contain one value per span")
        udl_values = [
            _non_negative(f"udl_n_per_m[{index}]", value)
            for index, value in enumerate(udl_n_per_m)
        ]

    if point_loads_by_span is None:
        point_load_groups: list[list[BeamPointLoad]] = [[] for _ in lengths]
    else:
        if (
            not isinstance(point_loads_by_span, Sequence)
            or isinstance(point_loads_by_span, (str, bytes))
        ):
            raise TypeError("point_loads_by_span must be a sequence")
        if len(point_loads_by_span) != span_count:
            raise ValueError("point_loads_by_span must contain one sequence per span")
        point_load_groups = []
        for span_index, loads in enumerate(point_loads_by_span):
            if not isinstance(loads, Sequence) or isinstance(loads, (str, bytes)):
                raise TypeError(f"point_loads_by_span[{span_index}] must be a sequence")
            checked: list[BeamPointLoad] = []
            for load in loads:
                if not isinstance(load, BeamPointLoad):
                    raise TypeError("each point load must be a BeamPointLoad")
                _point_position(
                    f"point_loads_by_span[{span_index}].position_m",
                    load.position_m,
                    lengths[span_index],
                )
                _non_negative("point load magnitude_n", load.magnitude_n)
                checked.append(load)
            point_load_groups.append(checked)

    distributed_load_groups: list[list[BeamDistributedLoad]] = [
        [BeamDistributedLoad(0.0, length, udl)] if udl > 0.0 else []
        for length, udl in zip(lengths, udl_values, strict=True)
    ]
    if distributed_loads_by_span is not None:
        if not isinstance(distributed_loads_by_span, (list, tuple)):
            raise TypeError("distributed_loads_by_span must be a sequence")
        if len(distributed_loads_by_span) != span_count:
            raise ValueError("distributed_loads_by_span must contain one sequence per span")
        for span_index, loads in enumerate(distributed_loads_by_span):
            if not isinstance(loads, (list, tuple)):
                raise TypeError(f"distributed_loads_by_span[{span_index}] must be a sequence")
            for load in loads:
                if not isinstance(load, BeamDistributedLoad):
                    raise TypeError("each distributed load must be a BeamDistributedLoad")
                _point_position("distributed load start_m", load.start_m, lengths[span_index])
                _point_position("distributed load end_m", load.end_m, lengths[span_index])
                if load.end_m <= load.start_m:
                    raise ValueError("distributed load end_m must exceed start_m")
                distributed_load_groups[span_index].append(load)

    # Only rotations are unknown because vertical displacement is restrained
    # at every support. Assemble the rotational block of each Euler-Bernoulli
    # beam element stiffness matrix and its consistent load vector.
    stiffness = [[0.0 for _ in range(node_count)] for _ in range(node_count)]
    load_vector = [0.0 for _ in range(node_count)]

    for index, length in enumerate(lengths):
        point_loads = point_load_groups[index]
        distributed_loads = distributed_load_groups[index]
        k_factor = ei / length
        stiffness[index][index] += 4.0 * k_factor
        stiffness[index][index + 1] += 2.0 * k_factor
        stiffness[index + 1][index] += 2.0 * k_factor
        stiffness[index + 1][index + 1] += 4.0 * k_factor

        for distributed_load in distributed_loads:
            components = _distributed_load_consistent_components(length, distributed_load)
            load_vector[index] += components[1]
            load_vector[index + 1] += components[3]
        for point_load in point_loads:
            ratio = point_load.position_m / length
            n2 = length * (ratio - 2.0 * ratio**2 + ratio**3)
            n4 = length * (-ratio**2 + ratio**3)
            load_vector[index] -= point_load.magnitude_n * n2
            load_vector[index + 1] -= point_load.magnitude_n * n4

    rotations = _solve_linear_system(stiffness, load_vector)

    support_reactions = [0.0 for _ in range(node_count)]
    span_results: list[ContinuousSpanResult] = []
    total_load = 0.0

    for index, length in enumerate(lengths):
        point_loads = point_load_groups[index]
        distributed_loads = distributed_load_groups[index]
        theta_left = rotations[index]
        theta_right = rotations[index + 1]

        # Consistent element load vector for [v_left, theta_left, v_right, theta_right].
        f1 = f2 = f3 = f4 = 0.0
        for distributed_load in distributed_loads:
            components = _distributed_load_consistent_components(length, distributed_load)
            f1 += components[0]
            f2 += components[1]
            f3 += components[2]
            f4 += components[3]
        for point_load in point_loads:
            ratio = point_load.position_m / length
            n1 = 1.0 - 3.0 * ratio**2 + 2.0 * ratio**3
            n2 = length * (ratio - 2.0 * ratio**2 + ratio**3)
            n3 = 3.0 * ratio**2 - 2.0 * ratio**3
            n4 = length * (-ratio**2 + ratio**3)
            f1 -= point_load.magnitude_n * n1
            f2 -= point_load.magnitude_n * n2
            f3 -= point_load.magnitude_n * n3
            f4 -= point_load.magnitude_n * n4

        rotation_sum = theta_left + theta_right
        left_shear = 6.0 * ei / length**2 * rotation_sum - f1
        right_end_action = -6.0 * ei / length**2 * rotation_sum - f3
        left_end_moment = -(
            ei / length * (4.0 * theta_left + 2.0 * theta_right) - f2
        )
        right_end_moment = (
            ei / length * (2.0 * theta_left + 4.0 * theta_right) - f4
        )

        support_reactions[index] += left_shear
        support_reactions[index + 1] += right_end_action
        total_load += sum(
            load.magnitude_n_per_m * (load.end_m - load.start_m)
            for load in distributed_loads
        ) + sum(load.magnitude_n for load in point_loads)

        sorted_loads = sorted(point_loads, key=lambda load: load.position_m)
        load_positions = sorted({load.position_m for load in sorted_loads})
        all_breakpoints = sorted({
            0.0, length, *load_positions,
            *(point for load in distributed_loads for point in (load.start_m, load.end_m)),
        })

        def shear_before(x: float) -> float:
            return (
                left_shear
                - sum(
                    load.magnitude_n_per_m * max(0.0, min(x, load.end_m) - load.start_m)
                    for load in distributed_loads
                )
                - sum(load.magnitude_n for load in sorted_loads if load.position_m < x)
            )

        def shear_after(x: float) -> float:
            return (
                left_shear
                - sum(
                    load.magnitude_n_per_m * max(0.0, min(x, load.end_m) - load.start_m)
                    for load in distributed_loads
                )
                - sum(load.magnitude_n for load in sorted_loads if load.position_m <= x)
            )

        def distributed_integral(x: float, power: int, divisor: float) -> float:
            return sum(
                load.magnitude_n_per_m
                * (max(0.0, x - load.start_m)**power - max(0.0, x - load.end_m)**power)
                / divisor
                for load in distributed_loads
            )

        def moment_at(x: float) -> float:
            return (
                left_end_moment
                + left_shear * x
                - distributed_integral(x, 2, 2.0)
                - sum(
                    load.magnitude_n * max(0.0, x - load.position_m)
                    for load in sorted_loads
                )
            )

        shear_values = []
        for position in all_breakpoints:
            shear_values.extend([shear_before(position), shear_after(position)])
        max_shear = max((abs(value) for value in shear_values), default=0.0)

        moment_candidates = list(all_breakpoints)
        for start, end in zip(all_breakpoints, all_breakpoints[1:], strict=False):
            if end <= start:
                continue
            midpoint = (start + end) / 2.0
            active_intensity = sum(
                load.magnitude_n_per_m
                for load in distributed_loads
                if load.start_m <= midpoint < load.end_m
            )
            if active_intensity > 0.0:
                zero_shear = start + shear_after(start) / active_intensity
                if start < zero_shear < end:
                    moment_candidates.append(zero_shear)

        moment_location = max(moment_candidates, key=lambda x: abs(moment_at(x)))
        max_moment = moment_at(moment_location)

        def deflection_at(x: float) -> float:
            point_integral = sum(
                load.magnitude_n * max(0.0, x - load.position_m)**3 / 6.0
                for load in sorted_loads
            )
            integral = (
                left_end_moment * x**2 / 2.0
                + left_shear * x**3 / 6.0
                - distributed_integral(x, 4, 24.0)
                - point_integral
            )
            return -theta_left * x - integral / ei

        def slope_at(x: float) -> float:
            point_integral = sum(
                load.magnitude_n * max(0.0, x - load.position_m)**2 / 2.0
                for load in sorted_loads
            )
            integral = (
                left_end_moment * x
                + left_shear * x**2 / 2.0
                - distributed_integral(x, 3, 6.0)
                - point_integral
            )
            return -theta_left - integral / ei

        deflection_candidates = [0.0, length]
        deflection_breakpoints = all_breakpoints
        for start, end in zip(deflection_breakpoints, deflection_breakpoints[1:], strict=False):
            if end <= start:
                continue
            divisions = 64
            previous_x = start
            previous_slope = slope_at(previous_x)
            for step in range(1, divisions + 1):
                current_x = start + (end - start) * step / divisions
                current_slope = slope_at(current_x)
                if previous_slope == 0.0:
                    deflection_candidates.append(previous_x)
                elif previous_slope * current_slope < 0.0:
                    lower, upper = previous_x, current_x
                    lower_slope = previous_slope
                    for _ in range(60):
                        middle = (lower + upper) / 2.0
                        middle_slope = slope_at(middle)
                        if lower_slope * middle_slope <= 0.0:
                            upper = middle
                        else:
                            lower = middle
                            lower_slope = middle_slope
                    deflection_candidates.append((lower + upper) / 2.0)
                previous_x = current_x
                previous_slope = current_slope

        deflection_location = max(
            deflection_candidates,
            key=lambda x: abs(deflection_at(x)),
        )
        signed_deflection = deflection_at(deflection_location)

        span_results.append(
            ContinuousSpanResult(
                span_m=length,
                left_end_moment_nm=left_end_moment,
                right_end_moment_nm=right_end_moment,
                max_shear_force_n=max_shear,
                max_bending_moment_nm=max_moment,
                max_bending_moment_location_m=moment_location,
                max_deflection_m=abs(signed_deflection),
                max_deflection_signed_m=signed_deflection,
                max_deflection_location_m=deflection_location,
            )
        )

    return ContinuousBeamResult(
        support_reactions_n=tuple(support_reactions),
        support_rotations_rad=tuple(rotations),
        spans=tuple(span_results),
        total_applied_load_n=total_load,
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
    if not isinstance(beam_result, (BeamResult, ContinuousSpanResult)):
        raise TypeError("beam_result must be a BeamResult or ContinuousSpanResult")
    section_modulus = _positive("section_modulus_m3", section_modulus_m3)
    stress_mpa = abs(beam_result.max_bending_moment_nm) / section_modulus / 1_000_000.0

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
    if not isinstance(beam_result, (BeamResult, ContinuousSpanResult)):
        raise TypeError("beam_result must be a BeamResult or ContinuousSpanResult")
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
