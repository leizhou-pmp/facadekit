# Aluminium section properties

The `facadekit.section` module calculates geometric properties for simple solid and composite rectangular sections.

## Available section builders

### Solid rectangle

`rectangular_solid_section(width_m, height_m)`

Returns properties for a solid rectangle centred at the coordinate origin.

### Rectangular hollow section (RHS)

`rectangular_hollow_section(width_m, height_m, wall_thickness_m)`

Uses outside dimensions and a uniform wall thickness. The four wall plates are modelled as non-overlapping rectangles.

The idealised area is:

[
A=BH-(B-2t)(H-2t)
]

The centroid is at the centre for this symmetric geometry. The centroidal second moments are:

[
I_x=\frac{BH^3-(B-2t)(H-2t)^3}{12}
]

[
I_y=\frac{HB^3-(H-2t)(B-2t)^3}{12}
]

Corner radii and manufacturing details are ignored.

### Composite rectangular section

`composite_rectangular_section(parts)`

Builds sections from `RectangularPart(x_m, y_m, width_m, height_m)` elements. Each part is a solid rectangle located by its lower-left corner. Parts may touch at edges but must not overlap in area; overlap is rejected to prevent double-counting.

This model can represent simple T, I, L, channel-like, and built-up shapes when they can be decomposed into non-overlapping rectangles. It does not represent curved profiles or arbitrary polygons.

## Returned properties

| Property | Unit | Description |
|---|---|---|
| `area_m2` | m² | Total material area |
| `centroid_x_m`, `centroid_y_m` | m | Centroid coordinates |
| `second_moment_area_x_m4` | m⁴ | (I_x), about centroidal horizontal axis |
| `second_moment_area_y_m4` | m⁴ | (I_y), about centroidal vertical axis |
| `product_moment_area_xy_m4` | m⁴ | (int (x-c_x)(y-c_y)dA) |
| `section_modulus_x_top_m3` | m³ | (I_x) divided by top-fibre distance |
| `section_modulus_x_bottom_m3` | m³ | (I_x) divided by bottom-fibre distance |
| `section_modulus_y_right_m3` | m³ | (I_y) divided by right-fibre distance |
| `section_modulus_y_left_m3` | m³ | (I_y) divided by left-fibre distance |
| `radius_gyration_x_m`, `radius_gyration_y_m` | m | (sqrt{I/A}) about each centroidal axis |

The x axis is horizontal and the y axis is vertical. Positive x points right; positive y points up. The reported product moment uses the explicitly documented positive-integral convention.

## Using the section with the beam module

The section modulus and second moment can be passed directly to the beam result checks:

```python
from facadekit.beam import check_bending_stress, simply_supported_beam
from facadekit.section import rectangular_hollow_section

section = rectangular_hollow_section(0.1, 0.2, 0.005)
beam = simply_supported_beam(
    span_m=3.6,
    elastic_modulus_pa=70e9,
    second_moment_area_m4=section.second_moment_area_x_m4,
    udl_n_per_m=1_000.0,
)
stress = check_bending_stress(
    beam,
    section_modulus_m3=section.section_modulus_x_top_m3,
)
```

This connects geometric section properties to the elastic beam equations. The user remains responsible for selecting the bending axis and the correct section modulus for the load direction.

## Limitations

These are geometric properties only. The module does not calculate:

- torsion constant, warping constant, shear centre, or shear areas;
- local plate slenderness, local buckling, distortional buckling, or effective section properties;
- alloy/temper strengths, partial factors, or code resistance;
- corner radii, lips, grooves, screw ports, die details, or manufacturing tolerances;
- arbitrary CAD profiles, curved boundaries, or finite-element section properties.

Do not use the results as complete aluminium member design properties without confirming the real extrusion geometry and applicable design requirements.
