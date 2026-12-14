import pytest

from facadekit.beam import (
    BeamPointLoad,
    check_bending_stress,
    check_deflection,
    continuous_beam,
)


def test_two_equal_spans_under_full_length_udl():
    result = continuous_beam(
        span_lengths_m=[4.0, 4.0],
        elastic_modulus_pa=200e9,
        second_moment_area_m4=8e-6,
        udl_n_per_m=1_000.0,
    )

    assert result.total_applied_load_n == pytest.approx(8_000.0)
    assert result.support_reactions_n == pytest.approx((1_500.0, 5_000.0, 1_500.0))
    assert result.spans[0].left_end_moment_nm == pytest.approx(0.0, abs=1e-8)
    assert result.spans[0].right_end_moment_nm == pytest.approx(-2_000.0)
    assert result.spans[1].left_end_moment_nm == pytest.approx(-2_000.0)
    assert result.spans[1].right_end_moment_nm == pytest.approx(0.0, abs=1e-8)
    assert result.spans[0].max_bending_moment_nm == pytest.approx(-2_000.0)
    assert result.spans[1].max_bending_moment_nm == pytest.approx(-2_000.0)
    assert result.spans[0].max_deflection_m == pytest.approx(
        result.spans[1].max_deflection_m
    )
    assert result.spans[0].max_deflection_location_m == pytest.approx(
        4.0 - result.spans[1].max_deflection_location_m
    )


def test_continuous_beam_reactions_balance_udl_and_point_loads():
    result = continuous_beam(
        span_lengths_m=[3.0, 4.0, 5.0],
        elastic_modulus_pa=200e9,
        second_moment_area_m4=8e-6,
        udl_n_per_m=[100.0, 200.0, 300.0],
        point_loads_by_span=[
            [BeamPointLoad(position_m=1.0, magnitude_n=100.0)],
            [],
            [
                BeamPointLoad(position_m=2.0, magnitude_n=300.0),
                BeamPointLoad(position_m=4.0, magnitude_n=200.0),
            ],
        ],
    )

    assert result.total_applied_load_n == pytest.approx(3_200.0)
    assert sum(result.support_reactions_n) == pytest.approx(3_200.0)
    assert len(result.support_reactions_n) == 4
    assert len(result.spans) == 3


def test_internal_support_moment_is_continuous():
    result = continuous_beam(
        span_lengths_m=[4.0, 3.0],
        elastic_modulus_pa=200e9,
        second_moment_area_m4=8e-6,
        udl_n_per_m=[1_000.0, 500.0],
        point_loads_by_span=[
            [BeamPointLoad(position_m=1.0, magnitude_n=1_200.0)],
            [BeamPointLoad(position_m=2.0, magnitude_n=600.0)],
        ],
    )

    assert result.spans[0].right_end_moment_nm == pytest.approx(
        result.spans[1].left_end_moment_nm
    )
    assert sum(result.support_reactions_n) == pytest.approx(
        result.total_applied_load_n
    )


def test_single_point_load_in_continuous_two_span_system():
    result = continuous_beam(
        span_lengths_m=[4.0, 4.0],
        elastic_modulus_pa=200e9,
        second_moment_area_m4=8e-6,
        point_loads_by_span=[
            [BeamPointLoad(position_m=2.0, magnitude_n=1_000.0)],
            [],
        ],
    )

    assert sum(result.support_reactions_n) == pytest.approx(1_000.0)
    assert result.spans[0].max_shear_force_n > 0.0
    assert result.spans[0].max_bending_moment_nm != 0.0
    assert result.spans[0].max_deflection_m > 0.0


def test_continuous_span_results_can_be_checked_for_stress_and_deflection():
    result = continuous_beam(
        span_lengths_m=[4.0, 4.0],
        elastic_modulus_pa=200e9,
        second_moment_area_m4=8e-6,
        udl_n_per_m=1_000.0,
    )
    first_span = result.spans[0]
    stress = check_bending_stress(first_span, section_modulus_m3=1e-4)
    deflection = check_deflection(first_span, span_to_deflection_limit=250.0)

    assert stress.bending_stress_mpa == pytest.approx(20.0)
    assert deflection.deflection_m == pytest.approx(first_span.max_deflection_m)


def test_udl_scalar_applies_to_all_spans():
    result = continuous_beam(
        span_lengths_m=[2.0, 3.0],
        elastic_modulus_pa=200e9,
        second_moment_area_m4=8e-6,
        udl_n_per_m=500.0,
    )
    assert result.total_applied_load_n == pytest.approx(2_500.0)
    assert sum(result.support_reactions_n) == pytest.approx(2_500.0)


@pytest.mark.parametrize(
    "span_lengths",
    [[], [4.0], [0.0, 3.0], [4.0, -1.0], [4.0, float("inf")]],
)
def test_continuous_beam_rejects_invalid_spans(span_lengths):
    with pytest.raises(ValueError):
        continuous_beam(span_lengths, 200e9, 8e-6)


@pytest.mark.parametrize(
    "kwargs",
    [
        {"elastic_modulus_pa": 0.0},
        {"second_moment_area_m4": 0.0},
        {"udl_n_per_m": -1.0},
        {"udl_n_per_m": [100.0]},
        {"point_loads_by_span": [[]]},
        {"point_loads_by_span": [[BeamPointLoad(5.0, 100.0)], []]},
        {"point_loads_by_span": [[object()], []]},
    ],
)
def test_continuous_beam_rejects_invalid_inputs(kwargs):
    values = {
        "span_lengths_m": [4.0, 3.0],
        "elastic_modulus_pa": 200e9,
        "second_moment_area_m4": 8e-6,
        "udl_n_per_m": 0.0,
        "point_loads_by_span": [[], []],
    }
    values.update(kwargs)
    with pytest.raises((TypeError, ValueError)):
        continuous_beam(**values)


def test_beam_point_load_rejects_negative_values():
    with pytest.raises(ValueError):
        BeamPointLoad(-0.1, 100.0)
    with pytest.raises(ValueError):
        BeamPointLoad(0.1, -100.0)
