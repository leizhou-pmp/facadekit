"""Unit constants and conversion helpers used by FacadeKit."""

PA_PER_KPA = 1_000.0
MM_PER_M = 1_000.0


def pa_to_kpa(value_pa: float) -> float:
    """Convert pressure from pascals (Pa) to kilopascals (kPa)."""
    return value_pa / PA_PER_KPA


def kpa_to_pa(value_kpa: float) -> float:
    """Convert pressure from kilopascals (kPa) to pascals (Pa)."""
    return value_kpa * PA_PER_KPA


def mm_to_m(value_mm: float) -> float:
    """Convert length from millimetres (mm) to metres (m)."""
    return value_mm / MM_PER_M


def m_to_mm(value_m: float) -> float:
    """Convert length from metres (m) to millimetres (mm)."""
    return value_m * MM_PER_M
