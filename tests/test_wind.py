import pytest

from facadekit.wind import (
    mullion_line_load_kN_per_m,
    net_facade_pressure,
    panel_resultant_force_kN,
    velocity_pressure,
)


def test_velocity_pressure_reference_case():
    # q = 0.5 * 1.225 * 40² = 980 Pa
    assert velocity_pressure(40.0) == pytest.approx(980.0)


def test_velocity_pressure_custom_density():
    assert velocity_pressure(10.0, air_density=1.2) == pytest.approx(60.0)


def test_zero_wind_speed_gives_zero_pressure():
    assert velocity_pressure(0.0) == 0.0


@pytest.mark.parametrize("speed", [-0.1, float("inf"), float("nan")])
def test_invalid_wind_speed(speed):
    with pytest.raises(ValueError):
        velocity_pressure(speed)


@pytest.mark.parametrize("density", [0.0, -1.0, float("inf"), float("nan")])
def test_invalid_density(density):
    with pytest.raises(ValueError):
        velocity_pressure(10.0, air_density=density)


@pytest.mark.parametrize("value", [True, "20", None])
def test_rejects_non_numeric_velocity_inputs(value):
    with pytest.raises(TypeError):
        velocity_pressure(value)


def test_net_facade_pressure_with_equal_reference_pressures():
    # p = 980 * (-0.8) - 980 * 0.2 = -980 Pa (outward suction)
    assert net_facade_pressure(980.0, -0.8, 980.0, 0.2) == pytest.approx(-980.0)


def test_net_facade_pressure_defaults_internal_pressure_to_external():
    assert net_facade_pressure(1_000.0, 0.8, internal_pressure_coefficient=-0.2) == (
        pytest.approx(1_000.0)
    )


def test_net_facade_pressure_supports_different_reference_pressures():
    # p = 1,000 * 0.8 - 900 * (-0.2) = 980 Pa
    assert net_facade_pressure(1_000.0, 0.8, 900.0, -0.2) == pytest.approx(980.0)


@pytest.mark.parametrize(
    "q_external, cpe, q_internal, cpi",
    [
        (-1.0, 0.8, 1_000.0, 0.2),
        (1_000.0, 0.8, -1.0, 0.2),
        (float("inf"), 0.8, 1_000.0, 0.2),
        (1_000.0, float("nan"), 1_000.0, 0.2),
    ],
)
def test_invalid_net_pressure_inputs(q_external, cpe, q_internal, cpi):
    with pytest.raises(ValueError):
        net_facade_pressure(q_external, cpe, q_internal, cpi)


def test_panel_resultant_force():
    assert panel_resultant_force_kN(-980.0, 3.6) == pytest.approx(-3.528)


def test_mullion_line_load():
    assert mullion_line_load_kN_per_m(-980.0, 1.5) == pytest.approx(-1.47)


@pytest.mark.parametrize("area", [0.0, -1.0, float("inf"), float("nan")])
def test_invalid_panel_area(area):
    with pytest.raises(ValueError):
        panel_resultant_force_kN(500.0, area)


@pytest.mark.parametrize("width", [0.0, -1.0, float("inf"), float("nan")])
def test_invalid_mullion_tributary_width(width):
    with pytest.raises(ValueError):
        mullion_line_load_kN_per_m(500.0, width)
