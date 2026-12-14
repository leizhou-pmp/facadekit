import pytest

from facadekit.wind import velocity_pressure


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
def test_rejects_non_numeric_values(value):
    with pytest.raises(TypeError):
        velocity_pressure(value)
