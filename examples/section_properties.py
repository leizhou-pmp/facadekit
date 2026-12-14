"""Worked examples for rectangular and composite facade extrusion sections."""

from facadekit.beam import check_bending_stress, simply_supported_beam
from facadekit.section import (
    RectangularPart,
    composite_rectangular_section,
    rectangular_hollow_section,
)


def main() -> None:
    rhs = rectangular_hollow_section(
        width_m=0.1,
        height_m=0.2,
        wall_thickness_m=0.005,
    )
    print("100 x 200 x 5 mm idealised RHS")
    print(f"Area: {rhs.area_m2 * 1e6:.1f} mm²")
    print(f"Ix: {rhs.second_moment_area_x_m4 * 1e12:.1f} mm⁴")
    print(f"Iy: {rhs.second_moment_area_y_m4 * 1e12:.1f} mm⁴")
    print(f"Sx: {rhs.section_modulus_x_top_m3 * 1e9:.1f} x 10³ mm³")

    # Example T-like built-up shape; the rectangles touch but do not overlap.
    t_section = composite_rectangular_section(
        [
            RectangularPart(0.0, 0.0, 0.01, 0.09),
            RectangularPart(0.0, 0.09, 0.06, 0.01),
        ]
    )
    print(f"T-like section centroid: ({t_section.centroid_x_m * 1000:.1f}, "
          f"{t_section.centroid_y_m * 1000:.1f}) mm")

    beam = simply_supported_beam(
        span_m=3.6,
        elastic_modulus_pa=70e9,
        second_moment_area_m4=rhs.second_moment_area_x_m4,
        udl_n_per_m=1_000.0,
    )
    stress = check_bending_stress(
        beam,
        section_modulus_m3=rhs.section_modulus_x_top_m3,
    )
    print(f"Illustrative elastic bending stress: {stress.bending_stress_mpa:.2f} MPa")


if __name__ == "__main__":
    main()
