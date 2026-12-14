import pytest

from facadekit.materials import (
    get_aluminium_extrusion_material,
    list_aluminium_extrusion_materials,
)


@pytest.mark.parametrize(
    ("alloy", "temper", "thickness", "tensile", "yield_strength", "modulus"),
    [
        ("6060", "T5", 5.0, 150.0, 110.0, None),
        ("6060", "T5", 12.0, 150.0, 110.0, None),
        ("6060", "T5", 12.01, 145.0, 105.0, None),
        ("6061", "T6", 100.0, 260.0, 240.0, 69.0),
        ("6063", "T5", 5.0, 150.0, 110.0, 69.0),
        ("6063", "T5", 12.01, 145.0, 105.0, 69.0),
        ("6063", "T6", 25.0, 205.0, 170.0, 69.0),
        ("6063", "T6", 25.01, 185.0, 160.0, 69.0),
        ("6082", "T5", 6.0, 270.0, 230.0, 69.0),
        ("6082", "T6", 20.0, 295.0, 255.0, 69.0),
        ("6082", "T6", 20.01, 310.0, 270.0, 69.0),
        ("6082", "T6", 150.01, 280.0, 240.0, 69.0),
    ],
)
def test_material_lookup_matches_published_product_property_limits(
    alloy, temper, thickness, tensile, yield_strength, modulus
):
    record = get_aluminium_extrusion_material(alloy, temper, thickness)

    assert record.minimum_tensile_strength_mpa == pytest.approx(tensile)
    assert record.minimum_yield_strength_mpa == pytest.approx(yield_strength)
    assert record.typical_elastic_modulus_gpa == modulus
    assert record.product_form == "extruded"
    assert "Table 13" in record.strength_source
    assert record.source_url.startswith("https://")


def test_material_lookup_is_case_and_whitespace_insensitive():
    record = get_aluminium_extrusion_material(" 6063 ", " t6 ", 10.0)

    assert record.alloy == "6063"
    assert record.temper == "T6"


def test_material_lookup_rejects_unsupported_thickness_without_extrapolation():
    with pytest.raises(ValueError, match="available thickness band"):
        get_aluminium_extrusion_material("6063", "T5", 25.01)


def test_material_lookup_rejects_unsupported_alloy_or_temper():
    with pytest.raises(ValueError, match="Unsupported"):
        get_aluminium_extrusion_material("6063", "T4", 5.0)


@pytest.mark.parametrize("thickness", [0.0, -0.1, float("inf"), float("nan")])
def test_material_lookup_rejects_non_positive_or_non_finite_thickness(thickness):
    with pytest.raises(ValueError):
        get_aluminium_extrusion_material("6063", "T5", thickness)


@pytest.mark.parametrize("value", [True, "5", None])
def test_material_lookup_rejects_invalid_thickness_types(value):
    with pytest.raises(TypeError):
        get_aluminium_extrusion_material("6063", "T5", value)


@pytest.mark.parametrize(("alloy", "temper"), [("", "T5"), ("6063", ""), (None, "T5")])
def test_material_lookup_rejects_invalid_grade_inputs(alloy, temper):
    with pytest.raises(TypeError):
        get_aluminium_extrusion_material(alloy, temper, 5.0)


def test_material_catalog_is_immutable_and_has_no_strength_design_function():
    records = list_aluminium_extrusion_materials()

    assert isinstance(records, tuple)
    assert len(records) == 12
