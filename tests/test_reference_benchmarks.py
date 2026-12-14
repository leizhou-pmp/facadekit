"""Independent closed-form reference cases for beam analysis routines."""

import pytest

from facadekit.beam import cantilever_beam, continuous_beam, simply_supported_beam


def test_reference_eccentric_point_load_on_simply_supported_beam():
    # Statics: RA=P(L-a)/L, RB=Pa/L; Mmax=Pa(L-a)/L.
    # For x>a, the deflection maximum occurs at
    # L-x=sqrt((L²-a²)/3). The piecewise elastic curve gives the reference
    # deflection at that location.
    span = 4.0
    load = 1_200.0
    position = 1.0
    modulus = 200e9
    inertia = 8e-6

    result = simply_supported_beam(
        span_m=span,
        elastic_modulus_pa=modulus,
        second_moment_area_m4=inertia,
        midspan_point_load_n=load,
        point_load_position_m=position,
    )

    expected_deflection_position = span - ((span**2 - position**2) / 3.0) ** 0.5
    expected_deflection = (
        load
        * position
        * (span - expected_deflection_position)
        * (span**2 - position**2 - (span - expected_deflection_position) ** 2)
        / (6.0 * span * modulus * inertia)
    )

    assert result.left_reaction_n == pytest.approx(900.0)
    assert result.right_reaction_n == pytest.approx(300.0)
    assert result.max_shear_force_n == pytest.approx(900.0)
    assert result.max_bending_moment_nm == pytest.approx(900.0)
    assert result.max_bending_moment_location_m == pytest.approx(1.0)
    assert result.max_deflection_location_m == pytest.approx(
        expected_deflection_position
    )
    assert result.max_deflection_m == pytest.approx(expected_deflection)


def test_reference_internal_point_load_on_cantilever():
    # A point load P at distance a from the fixed end gives:
    # V_fixed=P, M_fixed=P*a and delta_tip=P*a²(3L-a)/(6EI).
    span = 3.0
    load = 1_200.0
    position = 1.0
    modulus = 200e9
    inertia = 8e-6

    result = cantilever_beam(
        span_m=span,
        elastic_modulus_pa=modulus,
        second_moment_area_m4=inertia,
        tip_point_load_n=load,
        point_load_position_m=position,
    )

    expected_tip_deflection = (
        load * position**2 * (3.0 * span - position)
        / (6.0 * modulus * inertia)
    )
    assert result.fixed_reaction_n == pytest.approx(1_200.0)
    assert result.fixed_end_moment_nm == pytest.approx(1_200.0)
    assert result.max_shear_force_n == pytest.approx(1_200.0)
    assert result.max_bending_moment_nm == pytest.approx(1_200.0)
    assert result.max_deflection_m == pytest.approx(expected_tip_deflection)
    assert result.max_deflection_location_m == pytest.approx(span)


def test_reference_two_equal_continuous_spans_under_full_udl():
    # Classic two-span result for equal spans and equal full-span UDL:
    # RA=RC=3wL/8, RB=5wL/4, MB=-wL²/8.
    # For the first span, integrating curvature with v(0)=v(L)=0 and
    # continuity at B gives y/(wL⁴/EI)=z/48-z³/16+z⁴/24.
    # Its stationary point in (0,1) is z=(1+sqrt(33))/16.
    span = 4.0
    intensity = 1_000.0
    modulus = 200e9
    inertia = 8e-6
    result = continuous_beam(
        span_lengths_m=[span, span],
        elastic_modulus_pa=modulus,
        second_moment_area_m4=inertia,
        udl_n_per_m=intensity,
    )

    z = (1.0 + 33.0**0.5) / 16.0
    expected_deflection_location = z * span
    expected_deflection = (
        intensity * span**4 / (modulus * inertia)
        * (z / 48.0 - z**3 / 16.0 + z**4 / 24.0)
    )

    assert result.support_reactions_n == pytest.approx((1_500.0, 5_000.0, 1_500.0))
    assert result.spans[0].right_end_moment_nm == pytest.approx(-2_000.0)
    assert result.spans[1].left_end_moment_nm == pytest.approx(-2_000.0)
    assert result.spans[0].max_deflection_location_m == pytest.approx(
        expected_deflection_location, abs=1e-8
    )
    assert result.spans[0].max_deflection_m == pytest.approx(
        expected_deflection, abs=1e-10
    )


def test_reference_two_equal_spans_with_udl_on_first_span_only():
    # Three-moment equation for M_A=M_C=0 and equal spans gives
    # M_B=-wL²/24 when only span AB carries full-span UDL.
    # Span statics then give RA=11wL/24, RB=7wL/12, RC=-wL/24.
    span = 4.0
    intensity = 1_000.0
    result = continuous_beam(
        span_lengths_m=[span, span],
        elastic_modulus_pa=200e9,
        second_moment_area_m4=8e-6,
        udl_n_per_m=[intensity, 0.0],
    )

    assert result.total_applied_load_n == pytest.approx(4_000.0)
    assert result.support_reactions_n == pytest.approx(
        (intensity * span * 11.0 / 24.0,
         intensity * span * 7.0 / 12.0,
         -intensity * span / 24.0)
    )
    assert result.spans[0].right_end_moment_nm == pytest.approx(
        -intensity * span**2 / 24.0
    )
    assert result.spans[1].left_end_moment_nm == pytest.approx(
        -intensity * span**2 / 24.0
    )
