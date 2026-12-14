"""Cross-section properties for simple rectangular extrusion idealisations.

The composite-section solver accepts non-overlapping, axis-aligned rectangles.
It calculates geometric properties only; it does not calculate aluminium
design strength, local buckling, torsional/warping constants, or code capacity.
"""

from collections.abc import Sequence
from dataclasses import dataclass
from math import isfinite, sqrt


def _finite_real(name: str, value: float) -> float:
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise TypeError(f"{name} must be a real number")
    if not isfinite(value):
        raise ValueError(f"{name} must be finite")
    return float(value)


def _positive(name: str, value: float) -> float:
    result = _finite_real(name, value)
    if result <= 0:
        raise ValueError(f"{name} must be greater than zero")
    return result


@dataclass(frozen=True)
class RectangularPart:
    """One solid rectangular component, located by its lower-left corner.

    Coordinates, width, and height are in metres. Parts in a composite section
    must not overlap in area; touching edges are permitted.
    """

    x_m: float
    y_m: float
    width_m: float
    height_m: float

    def __post_init__(self) -> None:
        _finite_real("x_m", self.x_m)
        _finite_real("y_m", self.y_m)
        _positive("width_m", self.width_m)
        _positive("height_m", self.height_m)


@dataclass(frozen=True)
class SectionProperties:
    """Geometric properties about centroidal x and y axes."""

    area_m2: float
    centroid_x_m: float
    centroid_y_m: float
    second_moment_area_x_m4: float
    second_moment_area_y_m4: float
    product_moment_area_xy_m4: float
    section_modulus_x_top_m3: float
    section_modulus_x_bottom_m3: float
    section_modulus_y_right_m3: float
    section_modulus_y_left_m3: float
    radius_gyration_x_m: float
    radius_gyration_y_m: float


def composite_rectangular_section(
    parts: Sequence[RectangularPart],
) -> SectionProperties:
    """Calculate properties of a section assembled from non-overlapping blocks.

    Coordinates use x horizontally to the right and y vertically upwards.
    The product second moment is defined here as integral((x-cx)*(y-cy) dA).
    Rectangles must not overlap in area; use a single rectangle for each solid
    region to avoid double-counting material.
    """
    if not isinstance(parts, Sequence) or isinstance(parts, (str, bytes)):
        raise TypeError("parts must be a sequence of RectangularPart objects")
    if not parts:
        raise ValueError("parts must contain at least one rectangle")
    if any(not isinstance(part, RectangularPart) for part in parts):
        raise TypeError("every part must be a RectangularPart")

    tolerance = 1e-12
    for index, first in enumerate(parts):
        for second in parts[index + 1 :]:
            overlap_x = min(
                first.x_m + first.width_m,
                second.x_m + second.width_m,
            ) - max(first.x_m, second.x_m)
            overlap_y = min(
                first.y_m + first.height_m,
                second.y_m + second.height_m,
            ) - max(first.y_m, second.y_m)
            if overlap_x > tolerance and overlap_y > tolerance:
                raise ValueError("rectangular parts must not overlap in area")

    areas = [part.width_m * part.height_m for part in parts]
    total_area = sum(areas)
    centroid_x = sum(
        area * (part.x_m + part.width_m / 2.0)
        for area, part in zip(areas, parts, strict=True)
    ) / total_area
    centroid_y = sum(
        area * (part.y_m + part.height_m / 2.0)
        for area, part in zip(areas, parts, strict=True)
    ) / total_area

    inertia_x = 0.0
    inertia_y = 0.0
    product_xy = 0.0
    for area, part in zip(areas, parts, strict=True):
        dx = part.x_m + part.width_m / 2.0 - centroid_x
        dy = part.y_m + part.height_m / 2.0 - centroid_y
        inertia_x += part.width_m * part.height_m**3 / 12.0 + area * dy**2
        inertia_y += part.height_m * part.width_m**3 / 12.0 + area * dx**2
        product_xy += area * dx * dy

    x_min = min(part.x_m for part in parts)
    x_max = max(part.x_m + part.width_m for part in parts)
    y_min = min(part.y_m for part in parts)
    y_max = max(part.y_m + part.height_m for part in parts)

    distance_top = y_max - centroid_y
    distance_bottom = centroid_y - y_min
    distance_right = x_max - centroid_x
    distance_left = centroid_x - x_min

    if min(distance_top, distance_bottom, distance_right, distance_left) <= 0:
        raise ValueError("section centroid must lie inside its bounding extents")

    return SectionProperties(
        area_m2=total_area,
        centroid_x_m=centroid_x,
        centroid_y_m=centroid_y,
        second_moment_area_x_m4=inertia_x,
        second_moment_area_y_m4=inertia_y,
        product_moment_area_xy_m4=product_xy,
        section_modulus_x_top_m3=inertia_x / distance_top,
        section_modulus_x_bottom_m3=inertia_x / distance_bottom,
        section_modulus_y_right_m3=inertia_y / distance_right,
        section_modulus_y_left_m3=inertia_y / distance_left,
        radius_gyration_x_m=sqrt(inertia_x / total_area),
        radius_gyration_y_m=sqrt(inertia_y / total_area),
    )


def rectangular_solid_section(
    width_m: float,
    height_m: float,
) -> SectionProperties:
    """Calculate properties of a solid rectangle centred at the origin."""
    width = _positive("width_m", width_m)
    height = _positive("height_m", height_m)
    return composite_rectangular_section(
        [RectangularPart(-width / 2.0, -height / 2.0, width, height)]
    )


def rectangular_hollow_section(
    width_m: float,
    height_m: float,
    wall_thickness_m: float,
) -> SectionProperties:
    """Calculate properties of a uniform-wall rectangular hollow section (RHS).

    The four wall plates are represented as non-overlapping rectangles.
    Corner radii, welds, extrusion radii, and manufacturing tolerances are
    ignored. Dimensions are outside width, outside height, and wall thickness.
    """
    width = _positive("width_m", width_m)
    height = _positive("height_m", height_m)
    thickness = _positive("wall_thickness_m", wall_thickness_m)
    if 2.0 * thickness >= min(width, height):
        raise ValueError("wall thickness must be less than half the smaller outside dimension")

    inner_height = height - 2.0 * thickness
    parts = [
        RectangularPart(0.0, 0.0, width, thickness),
        RectangularPart(0.0, height - thickness, width, thickness),
        RectangularPart(0.0, thickness, thickness, inner_height),
        RectangularPart(width - thickness, thickness, thickness, inner_height),
    ]
    return composite_rectangular_section(parts)


def i_section(
    width_m: float,
    height_m: float,
    flange_thickness_m: float,
    web_thickness_m: float,
) -> SectionProperties:
    """Calculate properties of a doubly symmetric I-section (wide-flange/stiffener).

    Composed of top flange, bottom flange, and central web as non-overlapping
    rectangles. Corner fillets and radii are ignored.
    """
    width = _positive("width_m", width_m)
    height = _positive("height_m", height_m)
    flange_t = _positive("flange_thickness_m", flange_thickness_m)
    web_t = _positive("web_thickness_m", web_thickness_m)
    if 2.0 * flange_t >= height:
        raise ValueError("flange_thickness_m must be less than half of height_m")
    if web_t >= width:
        raise ValueError("web_thickness_m must be less than width_m")

    web_height = height - 2.0 * flange_t
    web_x = (width - web_t) / 2.0
    parts = [
        RectangularPart(0.0, 0.0, width, flange_t),
        RectangularPart(0.0, height - flange_t, width, flange_t),
        RectangularPart(web_x, flange_t, web_t, web_height),
    ]
    return composite_rectangular_section(parts)


def c_channel_section(
    width_m: float,
    height_m: float,
    flange_thickness_m: float,
    web_thickness_m: float,
) -> SectionProperties:
    """Calculate properties of a singly symmetric C-channel section (web at x=0).

    Composed of a vertical web along the left edge and horizontal top/bottom
    flanges extending to width_m. Corner fillets and lips are ignored.
    """
    width = _positive("width_m", width_m)
    height = _positive("height_m", height_m)
    flange_t = _positive("flange_thickness_m", flange_thickness_m)
    web_t = _positive("web_thickness_m", web_thickness_m)
    if 2.0 * flange_t >= height:
        raise ValueError("flange_thickness_m must be less than half of height_m")
    if web_t >= width:
        raise ValueError("web_thickness_m must be less than width_m")

    web_height = height - 2.0 * flange_t
    parts = [
        RectangularPart(0.0, 0.0, width, flange_t),
        RectangularPart(0.0, height - flange_t, width, flange_t),
        RectangularPart(0.0, flange_t, web_t, web_height),
    ]
    return composite_rectangular_section(parts)


def linear_mass_kg_per_m(area_m2: float, density_kg_per_m3: float = 2_700.0) -> float:
    """Return linear mass (kg/m) from cross-sectional area and material density."""
    area = _positive("area_m2", area_m2)
    density = _positive("density_kg_per_m3", density_kg_per_m3)
    return area * density
