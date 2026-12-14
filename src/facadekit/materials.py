"""Traceable aluminium extrusion property records.""" 

from dataclasses import dataclass
from math import isfinite

SOURCE_DOCUMENT = "Australian Aluminium Council, Aluminium Extrusion Manual, December 2023"
SOURCE_URL = "https://aluminium.org.au/wp-content/uploads/2024/01/Aluminium-Extrusion-Manual-Dec23.pdf"
STRENGTH_SOURCE = "Table 13, Mechanical Property Limits – Extruded Products, pp. 67–68"
MODULUS_SOURCE = "Table 28, Typical Mechanical Properties, p. 83"


@dataclass(frozen=True)
class AluminiumExtrusionMaterial:
    alloy: str
    temper: str
    minimum_thickness_exclusive_mm: float
    maximum_thickness_inclusive_mm: float | None
    minimum_tensile_strength_mpa: float
    minimum_yield_strength_mpa: float
    typical_elastic_modulus_gpa: float | None
    source_document: str = SOURCE_DOCUMENT
    strength_source: str = STRENGTH_SOURCE
    modulus_source: str | None = MODULUS_SOURCE
    source_url: str = SOURCE_URL
    product_form: str = "extruded"


_MATERIALS = (
    AluminiumExtrusionMaterial(
        "6060", "T5", 0.0, 12.0, 150.0, 110.0, None, modulus_source=None
    ),
    AluminiumExtrusionMaterial(
        "6060", "T5", 12.0, 25.0, 145.0, 105.0, None, modulus_source=None
    ),
    AluminiumExtrusionMaterial(
        "6060", "T6", 0.0, 25.0, 205.0, 170.0, None, modulus_source=None
    ),
    AluminiumExtrusionMaterial("6061", "T6", 0.0, None, 260.0, 240.0, 69.0),
    AluminiumExtrusionMaterial("6063", "T5", 0.0, 12.0, 150.0, 110.0, 69.0),
    AluminiumExtrusionMaterial("6063", "T5", 12.0, 25.0, 145.0, 105.0, 69.0),
    AluminiumExtrusionMaterial("6063", "T6", 0.0, 25.0, 205.0, 170.0, 69.0),
    AluminiumExtrusionMaterial("6063", "T6", 25.0, 150.0, 185.0, 160.0, 69.0),
    AluminiumExtrusionMaterial("6082", "T5", 0.0, 6.0, 270.0, 230.0, 69.0),
    AluminiumExtrusionMaterial("6082", "T6", 0.0, 20.0, 295.0, 255.0, 69.0),
    AluminiumExtrusionMaterial("6082", "T6", 20.0, 150.0, 310.0, 270.0, 69.0),
    AluminiumExtrusionMaterial("6082", "T6", 150.0, 200.0, 280.0, 240.0, 69.0),
)


def list_aluminium_extrusion_materials() -> tuple[AluminiumExtrusionMaterial, ...]:
    return _MATERIALS


def get_aluminium_extrusion_material(
    alloy: str, temper: str, thickness_mm: float
) -> AluminiumExtrusionMaterial:
    if not isinstance(alloy, str) or not alloy.strip():
        raise TypeError("alloy must be a non-empty string")
    if not isinstance(temper, str) or not temper.strip():
        raise TypeError("temper must be a non-empty string")
    if isinstance(thickness_mm, bool) or not isinstance(thickness_mm, (int, float)):
        raise TypeError("thickness_mm must be a real number")
    thickness = float(thickness_mm)
    if not isfinite(thickness):
        raise ValueError("thickness_mm must be finite")
    if thickness <= 0.0:
        raise ValueError("thickness_mm must be greater than zero")

    alloy_key = alloy.strip().upper().replace(" ", "")
    temper_key = temper.strip().upper().replace(" ", "")
    grade_records = tuple(
        record for record in _MATERIALS
        if record.alloy == alloy_key and record.temper == temper_key
    )
    for record in grade_records:
        upper_ok = (
            record.maximum_thickness_inclusive_mm is None
            or thickness <= record.maximum_thickness_inclusive_mm
        )
        if thickness > record.minimum_thickness_exclusive_mm and upper_ok:
            return record

    if grade_records:
        ranges = ", ".join(
            f"({record.minimum_thickness_exclusive_mm:g}, "
            f"{record.maximum_thickness_inclusive_mm:g}] mm"
            if record.maximum_thickness_inclusive_mm is not None
            else f"> {record.minimum_thickness_exclusive_mm:g} mm"
            for record in grade_records
        )
        raise ValueError(
            f"No {alloy_key} {temper_key} record for {thickness:g} mm; "
            f"available thickness band(s): {ranges}"
        )
    raise ValueError(f"Unsupported extrusion alloy/temper: {alloy_key} {temper_key}")
