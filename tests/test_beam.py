import pytest

from facadekit.beam import (
    BeamResult,
    cantilever_beam,
    check_bending_stress,
    check_deflection,
    simply_supported_beam,
)


def test_simply_supported_udl_only():
    result = simply_supported_beam(
        span_m=4.0,
        elastic_modulus_pa=200e9,
        second_moment_area_m4=8e-6,
        udl_n_per_m=1_000.0,
    )
    assert result.left_reaction_n == pytest.approx(2_000.0)
    assert result.right_reaction_n == pytest.approx(2_000.0)
    assert result.max_shear_force_n == pytest.approx(2_000.0)
    assert result.max_bending_moment_nm == pytest.approx(2_000.0)
    assert result.max_bending_moment_location_m == pytest.approx(2.0)
    assert result.max_deflection_m == pytest.approx(0.00208333333333)
    assert result.max_deflection_location_m == pytest.approx(2.0)


def test_simply_supported_midspan_point_load_only():
    result = simply_supported_beam(
        span_m=3.0,
        elastic_modulus_pa=200e9,
        second_moment_area_m4=8e-6,
        midspan_point_load_n=4_000.0,
    )
    assert result.left_reaction_n == pytest.approx(2_000.0)
    assert result.right_reaction_n == pytest.approx(2_000.0)
    assert result.max_bending_moment_nm == pytest.approx(3_000.0)
    assert result.max_bending_moment_location_m == pytest.approx(1.5)
    assert result.max_deflection_m == pytest.approx(0.00140625)
    assert result.max_deflection_location_m == pytest.approx(1.5)


def test_simply_supported_combined_symmetric_loads():
    result = simply_supported_beam(
        span_m=3.0,
        elastic_modulus_pa=200e9,
        second_moment_area_m4=8e-6,
        udl_n_per_m=1_500.0,
        midspan_point_load_n=3_000.0,
    )
    assert result.left_reaction_n == pytest.approx(3_750.0)
    assert result.right_reaction_n == pytest.approx(3_750.0)
    assert result.max_bending_moment_nm == pytest.approx(3_937.5)
    assert result.max_deflection_m == pytest.approx(0.00204345703125)
    assert result.max_deflection_location_m == pytest.approx(1.5)


def test_simply_supported_eccentric_point_load_only():
    result = simply_supported_beam(
        span_m=4.0,
        elastic_modulus_pa=200e9,
        second_moment_area_m4=8e-6,
        midspan_point_load_n=1_200.0,
        point_load_position_m=1.0,
    )
    assert result.left_reaction_n == pytest.approx(900.0)
    assert result.right_reaction_n == pytest.approx(300.0)
    assert result.max_shear_force_n == pytest.approx(900.0)
    assert result.max_bending_moment_nm == pytest.approx(900.0)
    assert result.max_bending_moment_location_m == pytest.approx(1.0)
    assert result.max_deflection_m == pytest.approx(0.00069877124297)
    assert result.max_deflection_location_m == pytest.approx(1.7639320225)


def test_simply_supported_eccentric_point_load_combined_with_udl():
    result = simply_supported_beam(
        span_m=6.0,
        elastic_modulus_pa=200e9,
        second_moment_area_m4=8e-6,
        udl_n_per_m=1_000.0,
        midspan_point_load_n=3_000.0,
        point_load_position_m=2.0,
    )
    assert result.left_reaction_n == pytest.approx(5_000.0)
    assert result.right_reaction_n == pytest.approx(4_000.0)
    assert result.max_shear_force_n == pytest.approx(5_000.0)
    assert result.max_bending_moment_nm == pytest.approx(8_000.0)
    assert result.max_bending_moment_location_m == pytest.approx(2.0)
    assert result.max_deflection_m == pytest.approx(0.0177631727165)
    assert result.max_deflection_location_m == pytest.approx(2.88967055039)


@pytest.mark.parametrize("position", [0.0, 4.0])
def test_simply_supported_point_load_at_support_has_no_span_effect(position):
    result = simply_supported_beam(
        span_m=4.0,
        elastic_modulus_pa=200e9,
        second_moment_area_m4=8e-6,
        midspan_point_load_n=1_000.0,
        point_load_position_m=position,
    )
    assert result.max_shear_force_n == pytest.approx(0.0)
    assert result.max_bending_moment_nm == pytest.approx(0.0)
    assert result.max_deflection_m == pytest.approx(0.0)


@pytest.mark.parametrize("position", [-0.01, 4.01, float("inf"), float("nan")])
def test_simply_supported_rejects_point_load_outside_span(position):
    with pytest.raises(ValueError):
        simply_supported_beam(
            4.0,
            200e9,
            8e-6,
            midspan_point_load_n=1_000.0,
            point_load_position_m=position,
        )


def test_cantilever_udl_only():
    result = cantilever_beam(
        span_m=2.0,
        elastic_modulus_pa=70e9,
        second_moment_area_m4=1e-5,
        udl_n_per_m=1_000.0,
    )
    assert result.fixed_reaction_n == pytest.approx(2_000.0)
    assert result.fixed_end_moment_nm == pytest.approx(2_000.0)
    assert result.max_shear_force_n == pytest.approx(2_000.0)
    assert result.max_bending_moment_nm == pytest.approx(2_000.0)
    assert result.max_bending_moment_location_m == pytest.approx(0.0)
    assert result.max_deflection_m == pytest.approx(0.00285714285714)
    assert result.max_deflection_location_m == pytest.approx(2.0)


def test_cantilever_tip_point_load_only():
    result = cantilever_beam(
        span_m=2.0,
        elastic_modulus_pa=70e9,
        second_moment_area_m4=1e-5,
        tip_point_load_n=2_000.0,
    )
    assert result.fixed_reaction_n == pytest.approx(2_000.0)
    assert result.fixed_end_moment_nm == pytest.approx(4_000.0)
    assert result.max_deflection_m == pytest.approx(0.00761904761905)


def test_cantilever_combined_loads():
    result = cantilever_beam(
        span_m=2.0,
        elastic_modulus_pa=70e9,
        second_moment_area_m4=1e-5,
        udl_n_per_m=1_000.0,
        tip_point_load_n=2_000.0,
    )
    assert result.fixed_reaction_n == pytest.approx(4_000.0)
    assert result.fixed_end_moment_nm == pytest.approx(6_000.0)
    assert result.max_deflection_m == pytest.approx(0.01047619047619)


def test_cantilever_point_load_at_arbitrary_position():
    result = cantilever_beam(
        span_m=3.0,
        elastic_modulus_pa=200e9,
        second_moment_area_m4=8e-6,
        tip_point_load_n=1_200.0,
        point_load_position_m=1.0,
    )
    assert result.fixed_reaction_n == pytest.approx(1_200.0)
    assert result.fixed_end_moment_nm == pytest.approx(1_200.0)
    assert result.max_shear_force_n == pytest.approx(1_200.0)
    assert result.max_bending_moment_nm == pytest.approx(1_200.0)
    assert result.max_deflection_m == pytest.approx(0.001)
    assert result.max_deflection_location_m == pytest.approx(3.0)


def test_cantilever_point_load_at_fixed_support_has_no_span_effect():
    result = cantilever_beam(
        span_m=3.0,
        elastic_modulus_pa=200e9,
        second_moment_area_m4=8e-6,
        tip_point_load_n=1_200.0,
        point_load_position_m=0.0,
    )
    assert result.fixed_reaction_n == pytest.approx(1_200.0)
    assert result.max_shear_force_n == pytest.approx(0.0)
    assert result.max_bending_moment_nm == pytest.approx(0.0)
    assert result.max_deflection_m == pytest.approx(0.0)


@pytest.mark.parametrize("position", [-0.01, 3.01, float("inf"), float("nan")])
def test_cantilever_rejects_point_load_outside_span(position):
    with pytest.raises(ValueError):
        cantilever_beam(3.0, 200e9, 8e-6, 0.0, 1_000.0, position)


def test_bending_stress_check_passes_and_fails():
    beam = cantilever_beam(
        span_m=2.0,
        elastic_modulus_pa=70e9,
        second_moment_area_m4=1e-5,
        tip_point_load_n=2_000.0,
    )
    passed = check_bending_stress(beam, 2e-4, allowable_bending_stress_mpa=25.0)
    failed = check_bending_stress(beam, 2e-4, allowable_bending_stress_mpa=15.0)
    assert passed.bending_stress_mpa == pytest.approx(20.0)
    assert passed.passes is True
    assert failed.passes is False


def test_bending_stress_can_be_reported_without_allowable_limit():
    beam = simply_supported_beam(3.0, 200e9, 8e-6, midspan_point_load_n=4_000.0)
    result = check_bending_stress(beam, section_modulus_m3=1e-4)
    assert result.bending_stress_mpa == pytest.approx(30.0)
    assert result.allowable_stress_mpa is None
    assert result.passes is None


def test_deflection_check():
    beam = cantilever_beam(
        span_m=2.0,
        elastic_modulus_pa=70e9,
        second_moment_area_m4=1e-5,
        tip_point_load_n=2_000.0,
    )
    result = check_deflection(beam, span_to_deflection_limit=200.0)
    assert result.allowable_deflection_m == pytest.approx(0.01)
    assert result.actual_span_to_deflection_ratio == pytest.approx(262.5)
    assert result.passes is True


def test_zero_load_deflection_check():
    beam = simply_supported_beam(3.0, 200e9, 8e-6)
    result = check_deflection(beam, 250.0)
    assert result.actual_span_to_deflection_ratio is None
    assert result.passes is True


@pytest.mark.parametrize(
    "kwargs",
    [
        {"span_m": 0.0},
        {"elastic_modulus_pa": 0.0},
        {"second_moment_area_m4": 0.0},
        {"udl_n_per_m": -1.0},
        {"midspan_point_load_n": -1.0},
    ],
)
def test_simply_supported_input_validation(kwargs):
    values = {
        "span_m": 3.0,
        "elastic_modulus_pa": 200e9,
        "second_moment_area_m4": 8e-6,
        "udl_n_per_m": 0.0,
        "midspan_point_load_n": 0.0,
    }
    values.update(kwargs)
    with pytest.raises(ValueError):
        simply_supported_beam(**values)


@pytest.mark.parametrize(
    "kwargs",
    [
        {"span_m": 0.0},
        {"elastic_modulus_pa": -1.0},
        {"second_moment_area_m4": -1.0},
        {"udl_n_per_m": -1.0},
        {"tip_point_load_n": -1.0},
    ],
)
def test_cantilever_input_validation(kwargs):
    values = {
        "span_m": 2.0,
        "elastic_modulus_pa": 70e9,
        "second_moment_area_m4": 1e-5,
        "udl_n_per_m": 0.0,
        "tip_point_load_n": 0.0,
    }
    values.update(kwargs)
    with pytest.raises(ValueError):
        cantilever_beam(**values)


@pytest.mark.parametrize("value", [True, "3", None, float("inf"), float("nan")])
def test_rejects_invalid_span_types_and_non_finite_values(value):
    with pytest.raises((TypeError, ValueError)):
        simply_supported_beam(value, 200e9, 8e-6)


@pytest.mark.parametrize("limit", [0.0, -1.0, float("inf"), float("nan")])
def test_deflection_limit_validation(limit):
    beam = simply_supported_beam(3.0, 200e9, 8e-6, udl_n_per_m=100.0)
    with pytest.raises(ValueError):
        check_deflection(beam, limit)


@pytest.mark.parametrize("section_modulus", [0.0, -1.0, float("inf"), float("nan")])
def test_section_modulus_validation(section_modulus):
    beam = simply_supported_beam(3.0, 200e9, 8e-6, udl_n_per_m=100.0)
    with pytest.raises(ValueError):
        check_bending_stress(beam, section_modulus)


def test_check_functions_reject_non_beam_results():
    with pytest.raises(TypeError):
        check_bending_stress("not a beam result", 1e-4)
    with pytest.raises(TypeError):
        check_deflection("not a beam result")


def test_beam_result_is_frozen():
    beam = simply_supported_beam(3.0, 200e9, 8e-6)
    assert isinstance(beam, BeamResult)
    with pytest.raises(AttributeError):
        beam.span_m = 5.0
