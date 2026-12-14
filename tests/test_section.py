import pytest

from facadekit.section import (
    RectangularPart,
    composite_rectangular_section,
    rectangular_hollow_section,
    rectangular_solid_section,
)


def test_solid_rectangle_properties():
    props = rectangular_solid_section(width_m=0.1, height_m=0.2)

    assert props.area_m2 == pytest.approx(0.02)
    assert props.centroid_x_m == pytest.approx(0.0)
    assert props.centroid_y_m == pytest.approx(0.0)
    assert props.second_moment_area_x_m4 == pytest.approx(0.1 * 0.2**3 / 12)
    assert props.second_moment_area_y_m4 == pytest.approx(0.2 * 0.1**3 / 12)
    assert props.product_moment_area_xy_m4 == pytest.approx(0.0)
    assert props.section_modulus_x_top_m3 == pytest.approx(0.0006666666667)
    assert props.section_modulus_x_bottom_m3 == pytest.approx(0.0006666666667)
    assert props.section_modulus_y_right_m3 == pytest.approx(0.0003333333333)
    assert props.section_modulus_y_left_m3 == pytest.approx(0.0003333333333)


def test_rectangular_hollow_section_reference_properties():
    props = rectangular_hollow_section(
        width_m=0.1,
        height_m=0.2,
        wall_thickness_m=0.005,
    )

    assert props.area_m2 == pytest.approx(0.0029)
    assert props.centroid_x_m == pytest.approx(0.05)
    assert props.centroid_y_m == pytest.approx(0.1)
    assert props.second_moment_area_x_m4 == pytest.approx(1.522416666666667e-5)
    assert props.second_moment_area_y_m4 == pytest.approx(5.124166666666667e-6)
    assert props.product_moment_area_xy_m4 == pytest.approx(0.0, abs=1e-18)
    assert props.section_modulus_x_top_m3 == pytest.approx(1.522416666666667e-4)
    assert props.section_modulus_x_bottom_m3 == pytest.approx(1.522416666666667e-4)
    assert props.section_modulus_y_right_m3 == pytest.approx(1.0248333333333335e-4)
    assert props.section_modulus_y_left_m3 == pytest.approx(1.0248333333333335e-4)


def test_t_section_from_two_non_overlapping_rectangles():
    props = composite_rectangular_section(
        [
            RectangularPart(x_m=0.0, y_m=0.0, width_m=0.01, height_m=0.09),
            RectangularPart(x_m=0.0, y_m=0.09, width_m=0.06, height_m=0.01),
        ]
    )

    assert props.area_m2 == pytest.approx(0.0015)
    assert props.centroid_x_m == pytest.approx(0.015)
    assert props.centroid_y_m == pytest.approx(0.065)
    assert props.second_moment_area_x_m4 == pytest.approx(1.5125e-6)
    assert props.second_moment_area_y_m4 == pytest.approx(4.125e-7)
    assert props.product_moment_area_xy_m4 == pytest.approx(4.5e-7)
    assert props.radius_gyration_x_m == pytest.approx((1.5125e-6 / 0.0015) ** 0.5)


def test_composite_rectangle_allows_edge_contact():
    props = composite_rectangular_section(
        [
            RectangularPart(0.0, 0.0, 0.02, 0.1),
            RectangularPart(0.02, 0.0, 0.03, 0.1),
        ]
    )
    assert props.area_m2 == pytest.approx(0.005)
    assert props.centroid_x_m == pytest.approx(0.025)
    assert props.centroid_y_m == pytest.approx(0.05)


def test_composite_rectangle_rejects_overlapping_parts():
    with pytest.raises(ValueError, match="must not overlap"):
        composite_rectangular_section(
            [
                RectangularPart(0.0, 0.0, 0.04, 0.04),
                RectangularPart(0.02, 0.02, 0.04, 0.04),
            ]
        )


def test_composite_section_requires_parts():
    with pytest.raises(ValueError):
        composite_rectangular_section([])
    with pytest.raises(TypeError):
        composite_rectangular_section("not parts")
    with pytest.raises(TypeError):
        composite_rectangular_section([object()])


@pytest.mark.parametrize(
    "args",
    [
        (0.0, 0.1, 0.005),
        (0.1, -0.2, 0.005),
        (0.1, 0.2, 0.0),
        (0.1, 0.2, 0.05),
        (0.1, 0.2, float("nan")),
    ],
)
def test_rhs_rejects_invalid_dimensions(args):
    with pytest.raises(ValueError):
        rectangular_hollow_section(*args)


@pytest.mark.parametrize(
    "args",
    [
        (0.0, 0.1),
        (0.1, -0.2),
        (0.1, float("inf")),
    ],
)
def test_solid_rectangle_rejects_invalid_dimensions(args):
    with pytest.raises(ValueError):
        rectangular_solid_section(*args)


def test_rectangle_rejects_non_finite_coordinates():
    with pytest.raises(ValueError):
        RectangularPart(float("nan"), 0.0, 0.1, 0.1)


def test_rectangle_rejects_non_positive_dimensions():
    with pytest.raises(ValueError):
        RectangularPart(0.0, 0.0, 0.1, 0.0)


def test_section_properties_are_immutable():
    props = rectangular_solid_section(0.1, 0.2)
    with pytest.raises(AttributeError):
        props.area_m2 = 1.0
