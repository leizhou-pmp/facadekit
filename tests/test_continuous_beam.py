import pytest

from facadekit.beam import (
    BeamDistributedLoad,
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


def test_partial_udl_has_correct_total_load_and_global_moment_equilibrium():
    result = continuous_beam(
        span_lengths_m=[4.0, 4.0],
        elastic_modulus_pa=200e9,
        second_moment_area_m4=8e-6,
        distributed_loads_by_span=[
            [BeamDistributedLoad(1.0, 3.0, 1_000.0)],
            [],
        ],
    )

    assert result.total_applied_load_n == pytest.approx(2_000.0)
    assert sum(result.support_reactions_n) == pytest.approx(2_000.0)
    # The patch resultant acts at x=2 m; take moments about the left support.
    assert (
        4.0 * result.support_reactions_n[1]
        + 8.0 * result.support_reactions_n[2]
    ) == pytest.approx(4_000.0)
    assert result.spans[0].right_end_moment_nm == pytest.approx(
        result.spans[1].left_end_moment_nm
    )


def test_adjacent_partial_patches_are_equivalent_to_full_span_udl():
    full_load = continuous_beam(
        span_lengths_m=[4.0, 4.0],
        elastic_modulus_pa=200e9,
        second_moment_area_m4=8e-6,
        udl_n_per_m=[1_000.0, 0.0],
    )
    split_load = continuous_beam(
        span_lengths_m=[4.0, 4.0],
        elastic_modulus_pa=200e9,
        second_moment_area_m4=8e-6,
        distributed_loads_by_span=[
            [
                BeamDistributedLoad(0.0, 2.0, 1_000.0),
                BeamDistributedLoad(2.0, 4.0, 1_000.0),
            ],
            [],
        ],
    )

    assert split_load.total_applied_load_n == pytest.approx(
        full_load.total_applied_load_n
    )
    assert split_load.support_reactions_n == pytest.approx(
        full_load.support_reactions_n
    )
    for split_span, full_span in zip(split_load.spans, full_load.spans, strict=True):
        assert split_span.left_end_moment_nm == pytest.approx(
            full_span.left_end_moment_nm
        )
        assert split_span.right_end_moment_nm == pytest.approx(
            full_span.right_end_moment_nm
        )
        assert split_span.max_bending_moment_nm == pytest.approx(
            full_span.max_bending_moment_nm
        )
        assert split_span.max_deflection_m == pytest.approx(
            full_span.max_deflection_m
        )


def test_full_span_and_overlapping_partial_udls_are_additive():
    result_from_legacy_and_patch = continuous_beam(
        span_lengths_m=[4.0, 4.0],
        elastic_modulus_pa=200e9,
        second_moment_area_m4=8e-6,
        udl_n_per_m=[1_000.0, 0.0],
        distributed_loads_by_span=[
            [BeamDistributedLoad(1.0, 3.0, 500.0)],
            [],
        ],
    )
    result_from_patches = continuous_beam(
        span_lengths_m=[4.0, 4.0],
        elastic_modulus_pa=200e9,
        second_moment_area_m4=8e-6,
        distributed_loads_by_span=[
            [
                BeamDistributedLoad(0.0, 4.0, 1_000.0),
                BeamDistributedLoad(1.0, 3.0, 500.0),
            ],
            [],
        ],
    )

    assert result_from_patches.total_applied_load_n == pytest.approx(5_000.0)
    assert result_from_patches.support_reactions_n == pytest.approx(
        result_from_legacy_and_patch.support_reactions_n
    )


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
        {"distributed_loads_by_span": [[object()], []]},
        {"distributed_loads_by_span": [[BeamDistributedLoad(1.0, 5.0, 100.0)], []]},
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



def test_beam_distributed_load_rejects_invalid_values():
    with pytest.raises(ValueError):
        BeamDistributedLoad(-0.1, 1.0, 100.0)
    with pytest.raises(ValueError):
        BeamDistributedLoad(0.0, 0.0, 100.0)
    with pytest.raises(ValueError):
        BeamDistributedLoad(0.0, 1.0, -100.0)
