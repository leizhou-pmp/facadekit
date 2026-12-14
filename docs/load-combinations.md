# User-defined load combinations

FacadeKit combines user-supplied scalar effects from named load cases. It does
not hard-code ULS/SLS factors or assert compliance with a particular standard.

```python
from facadekit.load_combinations import LoadCombination, combine_load_effects

effects = {
    "G": {"M_kNm": 12.0, "V_kN": 4.0},
    "W": {"M_kNm": -9.0, "V_kN": 5.0},
}
combo = LoadCombination("Project-defined combination", {"G": 1.2, "W": 1.5})
print(combine_load_effects(effects, combo))
```

The factors, load categories, simultaneity assumptions and governing standard
edition must be selected and verified by the responsible engineer. The
component-wise envelope is available through
`load_effect_envelope(effects_by_case)`.
