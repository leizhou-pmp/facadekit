# Transom analysis

The transom wrapper converts net facade pressure into tributary line load:

`w = p_net × h_trib`

Pressure is in Pa (N/m²), tributary height in m, and line load in N/m.
Positive pressure is inward; negative pressure is outward. The result retains
signed pressure and line load while reporting absolute demand magnitudes.

The model is a simply supported, prismatic Euler-Bernoulli beam under a
full-span UDL. It does not derive code wind coefficients or check connections,
shear capacity, local buckling, or aluminium alloy/temper capacity. Allowable
stress and deflection ratio are user-selected and are not derived from
AS/NZS 1664 or another standard.
