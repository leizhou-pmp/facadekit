"""Tests for new beam profile evaluation and I/C section helpers."""

import math

import pytest

from facadekit.beam import cantilever_beam, simply_supported_beam
from facadekit.beam_profile import evaluate_beam_profile
from facadekit.section import c_channel_section, i_section, linear_mass_kg_per_m


def test_i_section_closed_form_inertia():
    w, h, tf, tw = 0.10, 0.20, 0.01, 0.008
    props = i_section(w, h, tf, tw)
    expected_area = 2.0 * w * tf + (h - 2.0 * tf) * tw
    expected_ix = (w * h**3 - (w - tw) * (h - 2.0 * tf) ** 3) / 12.0
    assert math.isclose(props.area_m2, expected_area, rel_tol=1e-9)
    assert math.isclose(props.second_moment_area_x_m4, expected_ix, rel_tol=1e-9)
    assert math.isclose(props.centroid_x_m, w / 2.0, rel_tol=1e-9)
    assert math.isclose(props.centroid_y_m, h / 2.0, rel_tol=1e-9)


def test_c_channel_section_centroid_and_inertia():
    w, h, tf, tw = 0.06, 0.15, 0.006, 0.005
    props = c_channel_section(w, h, tf, tw)
    expected_area = 2.0 * w * tf + (h - 2.0 * tf) * tw
    expected_ix = (w * h**3 - (w - tw) * (h - 2.0 * tf) ** 3) / 12.0
    assert math.isclose(props.area_m2, expected_area, rel_tol=1e-9)
    assert math.isclose(props.second_moment_area_x_m4, expected_ix, rel_tol=1e-9)
    assert props.centroid_x_m < w / 2.0
    assert math.isclose(props.centroid_y_m, h / 2.0, rel_tol=1e-9)


def test_section_validation_and_linear_mass():
    with pytest.raises(ValueError):
        i_section(0.10, 0.20, 0.10, 0.008)
    with pytest.raises(ValueError):
        c_channel_section(0.05, 0.15, 0.005, 0.05)
    assert math.isclose(linear_mass_kg_per_m(0.001, 2700.0), 2.7, rel_tol=1e-9)


def test_evaluate_beam_profile_matches_simply_supported_and_cantilever():
    ss = simply_supported_beam(4.0, 70e9, 2e-5, udl_n_per_m=1500.0, midspan_point_load_n=1000.0)
    prof_ss = evaluate_beam_profile(
        "simply_supported", 4.0, 70e9, 2e-5, udl_n_per_m=1500.0, point_load_n=1000.0
    )
    assert math.isclose(max(prof_ss.moment_nm), ss.max_bending_moment_nm, rel_tol=1e-3)
    assert math.isclose(max(prof_ss.deflection_m), ss.max_deflection_m, rel_tol=1e-3)
    assert math.isclose(max(abs(v) for v in prof_ss.shear_n), ss.max_shear_force_n, rel_tol=1e-6)

    cant = cantilever_beam(2.5, 70e9, 2e-5, udl_n_per_m=1200.0, tip_point_load_n=800.0)
    prof_c = evaluate_beam_profile(
        "cantilever", 2.5, 70e9, 2e-5, udl_n_per_m=1200.0, point_load_n=800.0
    )
    assert math.isclose(abs(min(prof_c.moment_nm)), cant.max_bending_moment_nm, rel_tol=1e-6)
    assert math.isclose(max(prof_c.deflection_m), cant.max_deflection_m, rel_tol=1e-6)
