import pytest

from facadekit.units import kpa_to_pa, m_to_mm, mm_to_m, pa_to_kpa


def test_pressure_conversions():
    assert pa_to_kpa(2_500) == pytest.approx(2.5)
    assert kpa_to_pa(2.5) == pytest.approx(2_500)


def test_length_conversions():
    assert mm_to_m(1_250) == pytest.approx(1.25)
    assert m_to_mm(1.25) == pytest.approx(1_250)
