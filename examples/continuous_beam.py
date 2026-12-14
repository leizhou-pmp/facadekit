"""Worked example: a two-span continuous facade mullion.

Run after installing FacadeKit:
    python examples/continuous_beam.py
"""

from facadekit.beam import BeamPointLoad, continuous_beam


def main() -> None:
    result = continuous_beam(
        span_lengths_m=[4.0, 4.0],
        elastic_modulus_pa=70e9,
        second_moment_area_m4=8.0e-6,
        udl_n_per_m=[1_000.0, 1_000.0],
        point_loads_by_span=[
            [BeamPointLoad(position_m=2.0, magnitude_n=1_000.0)],
            [],
        ],
    )

    print("Vertical support reactions (upward positive):")
    for index, reaction in enumerate(result.support_reactions_n, start=1):
        print(f"  Support {index}: {reaction / 1_000:.3f} kN")

    print("\nSpan results:")
    for index, span in enumerate(result.spans, start=1):
        print(f"  Span {index}:")
        print(f"    Left end moment: {span.left_end_moment_nm / 1_000:.3f} kN·m")
        print(f"    Right end moment: {span.right_end_moment_nm / 1_000:.3f} kN·m")
        print(f"    Peak bending moment: {span.max_bending_moment_nm / 1_000:.3f} kN·m")
        print(f"    Peak shear: {span.max_shear_force_n / 1_000:.3f} kN")
        print(f"    Maximum deflection: {span.max_deflection_m * 1_000:.3f} mm")


if __name__ == "__main__":
    main()
