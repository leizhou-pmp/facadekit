import importlib.util

import pytest

from facadekit.beam import BeamDistributedLoad, BeamPointLoad, continuous_beam
from facadekit.load_combinations import (
    LoadCombination,
    combine_load_effects,
    load_effect_envelope,
)
from facadekit.report import CalculationReport, render_pdf_report, report_payload
from facadekit.transom import transom_analysis


def test_full_span_distribution_patch_matches_legacy_udl():
    legacy = continuous_beam([4.0, 4.0], 200e9, 8e-6, udl_n_per_m=[1_000.0, 0.0])
    explicit = continuous_beam(
        [4.0, 4.0], 200e9, 8e-6,
        distributed_loads_by_span=[[BeamDistributedLoad(0.0, 4.0, 1_000.0)], []],
    )
    assert explicit.support_reactions_n == pytest.approx(legacy.support_reactions_n)
    assert explicit.spans[0].left_end_moment_nm == pytest.approx(
        legacy.spans[0].left_end_moment_nm
    )
    assert explicit.spans[0].right_end_moment_nm == pytest.approx(
        legacy.spans[0].right_end_moment_nm
    )
    assert explicit.spans[0].max_deflection_m == pytest.approx(
        legacy.spans[0].max_deflection_m
    )


def test_partial_distributed_load_equilibrium_and_response():
    result = continuous_beam(
        [4.0, 3.0], 200e9, 8e-6,
        distributed_loads_by_span=[
            [BeamDistributedLoad(1.0, 3.0, 1_200.0)],
            [BeamDistributedLoad(0.0, 1.5, 400.0)],
        ],
    )
    expected = 2.0 * 1_200.0 + 1.5 * 400.0
    assert result.total_applied_load_n == pytest.approx(expected)
    assert sum(result.support_reactions_n) == pytest.approx(expected)
    assert result.spans[0].max_bending_moment_nm > 0
    assert result.spans[0].max_deflection_m > 0


def test_partial_udl_combines_with_point_load():
    result = continuous_beam(
        [4.0, 4.0], 200e9, 8e-6,
        distributed_loads_by_span=[[BeamDistributedLoad(0.5, 2.5, 500.0)], []],
        point_loads_by_span=[[BeamPointLoad(3.0, 200.0)], []],
    )
    assert result.total_applied_load_n == pytest.approx(1_200.0)
    assert sum(result.support_reactions_n) == pytest.approx(1_200.0)


def test_distributed_load_rejects_invalid_extent_and_outside_span():
    with pytest.raises(ValueError):
        BeamDistributedLoad(1.0, 1.0, 100.0)
    with pytest.raises(ValueError):
        continuous_beam(
            [4.0, 3.0], 200e9, 8e-6,
            distributed_loads_by_span=[[BeamDistributedLoad(1.0, 5.0, 100.0)], []],
        )


def test_load_combination_and_component_envelope():
    cases = {
        "G": {"M_kNm": 10.0, "V_kN": 2.0},
        "W": {"M_kNm": -8.0, "V_kN": 3.0},
    }
    combo = LoadCombination("User-defined combination", {"G": 1.2, "W": 1.5})
    combined = combine_load_effects(cases, combo)
    assert combined["M_kNm"] == pytest.approx(0.0)
    assert combined["V_kN"] == pytest.approx(6.9)
    assert load_effect_envelope(cases) == {
        "M_kNm": (-8.0, 10.0), "V_kN": (2.0, 3.0)
    }


def test_load_combinations_reject_missing_cases_and_mismatched_effect_keys():
    with pytest.raises(ValueError):
        combine_load_effects({"G": {"M": 1.0}}, LoadCombination("bad", {"W": 1.0}))
    with pytest.raises(ValueError):
        combine_load_effects(
            {"G": {"M": 1.0}, "W": {"V": 2.0}},
            LoadCombination("bad", {"G": 1.0, "W": 1.0}),
        )


def test_transom_pressure_converts_to_signed_line_load_and_demand():
    result = transom_analysis(
        span_m=2.0, elastic_modulus_pa=70e9, second_moment_area_m4=1e-6,
        section_modulus_m3=1e-5, net_pressure_pa=-800.0, tributary_height_m=1.2,
    )
    assert result.line_load_n_per_m == pytest.approx(-960.0)
    assert result.load_direction == "outward"
    assert result.beam.max_bending_moment_nm == pytest.approx(480.0)
    assert result.bending_stress.bending_stress_mpa == pytest.approx(48.0)


def test_transom_input_validation():
    with pytest.raises(ValueError):
        transom_analysis(0.0, 70e9, 1e-6, 1e-5, 800.0, 1.2)


def test_report_payload_and_pdf_rendering():
    report = CalculationReport(
        title="Mullion calculation", project_name="Example project",
        calculation_type="Simply supported beam",
        inputs={"span": "3.6 m", "pressure": "-1.0 kPa"},
        results={"maximum moment": "2.4 kN.m"},
        assumptions=("Prismatic Euler-Bernoulli beam.",),
        warnings=("Not a code compliance certificate.",),
    )
    payload = report_payload(report)
    assert payload["project_name"] == "Example project"
    assert payload["results"]["maximum moment"] == "2.4 kN.m"
    if importlib.util.find_spec("reportlab") is None:
        pytest.skip("ReportLab is an optional dependency")
    pdf = render_pdf_report(report)
    assert pdf.startswith(b"%PDF-")
    assert len(pdf) > 1_000


def test_partial_udl_two_span_three_moment_benchmark():
    # Two 4 m spans, EI constant. A 1 kN/m patch acts from 1 m to 3 m
    # of the first span only. The three-moment equation gives M_B = -687.5 N.m.
    result = continuous_beam(
        [4.0, 4.0],
        200e9,
        8e-6,
        distributed_loads_by_span=[
            [BeamDistributedLoad(1.0, 3.0, 1_000.0)],
            [],
        ],
    )
    assert result.spans[0].left_end_moment_nm == pytest.approx(0.0, abs=1e-8)
    assert result.spans[0].right_end_moment_nm == pytest.approx(-687.5)
    assert result.spans[1].left_end_moment_nm == pytest.approx(-687.5)
    assert result.spans[1].right_end_moment_nm == pytest.approx(0.0, abs=1e-8)
    assert result.support_reactions_n == pytest.approx(
        [828.125, 1_343.75, -171.875]
    )
    assert sum(result.support_reactions_n) == pytest.approx(2_000.0)
