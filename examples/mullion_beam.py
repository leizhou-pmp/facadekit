"""Worked example: a simply supported facade mullion idealisation.

Run after installing FacadeKit:
    python examples/mullion_beam.py
"""

from facadekit.beam import (
    check_bending_stress,
    check_deflection,
    simply_supported_beam,
)


def main() -> None:
    # Illustrative input values only; replace with project-specific properties.
    result = simply_supported_beam(
        span_m=3.6,
        elastic_modulus_pa=70e9,
        second_moment_area_m4=8.0e-6,
        udl_n_per_m=1_470.0,
    )
    stress = check_bending_stress(
        result,
        section_modulus_m3=2.0e-4,
        allowable_bending_stress_mpa=80.0,
    )
    deflection = check_deflection(result, span_to_deflection_limit=250.0)

    print(f"Left reaction: {result.left_reaction_n / 1_000:.3f} kN")
    print(f"Right reaction: {result.right_reaction_n / 1_000:.3f} kN")
    print(f"Maximum moment: {result.max_bending_moment_nm / 1_000:.3f} kN·m")
    print(f"Maximum deflection: {result.max_deflection_m * 1_000:.3f} mm")
    print(f"Elastic bending stress: {stress.bending_stress_mpa:.2f} MPa")
    print(f"Bending stress check: {'PASS' if stress.passes else 'FAIL'}")
    print(
        "Deflection check: "
        f"{'PASS' if deflection.passes else 'FAIL'} "
        f"(L/{deflection.actual_span_to_deflection_ratio:.1f})"
    )


if __name__ == "__main__":
    main()
