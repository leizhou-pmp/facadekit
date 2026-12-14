"""User-defined load combinations and effect envelopes."""
from collections.abc import Mapping
from dataclasses import dataclass
from math import isfinite
from types import MappingProxyType


def _finite(name: str, value: float) -> float:
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise TypeError(f"{name} must be a real number")
    if not isfinite(value):
        raise ValueError(f"{name} must be finite")
    return float(value)


@dataclass(frozen=True)
class LoadCombination:
    """A named set of user-defined factors applied to characteristic cases."""

    name: str
    factors: Mapping[str, float]

    def __post_init__(self) -> None:
        if not isinstance(self.name, str) or not self.name.strip():
            raise ValueError("name must be a non-empty string")
        if not isinstance(self.factors, Mapping) or not self.factors:
            raise ValueError("factors must be a non-empty mapping")
        checked: dict[str, float] = {}
        for case_name, factor in self.factors.items():
            if not isinstance(case_name, str) or not case_name.strip():
                raise ValueError("load case names must be non-empty strings")
            checked[case_name] = _finite(f"factor for {case_name}", factor)
        object.__setattr__(self, "factors", MappingProxyType(checked))


def combine_load_effects(
    effects_by_case: Mapping[str, Mapping[str, float]],
    combination: LoadCombination,
) -> dict[str, float]:
    """Combine matching scalar effects using explicitly supplied factors.

    Factors are not inferred from a building code or load category.
    """
    if not isinstance(effects_by_case, Mapping) or not effects_by_case:
        raise ValueError("effects_by_case must be a non-empty mapping")
    if not isinstance(combination, LoadCombination):
        raise TypeError("combination must be a LoadCombination")
    missing = set(combination.factors) - set(effects_by_case)
    if missing:
        raise ValueError(f"unknown load cases in combination: {sorted(missing)}")

    normalized: dict[str, dict[str, float]] = {}
    expected_keys: set[str] | None = None
    for case_name in combination.factors:
        values = effects_by_case[case_name]
        if not isinstance(values, Mapping) or not values:
            raise ValueError(f"effects for {case_name} must be a non-empty mapping")
        keys = set(values)
        if any(not isinstance(key, str) or not key for key in keys):
            raise ValueError("effect names must be non-empty strings")
        if expected_keys is None:
            expected_keys = keys
        elif keys != expected_keys:
            raise ValueError("all referenced load cases must contain identical effect keys")
        normalized[case_name] = {
            key: _finite(f"{case_name}.{key}", value) for key, value in values.items()
        }

    assert expected_keys is not None
    return {
        effect: sum(
            combination.factors[case_name] * normalized[case_name][effect]
            for case_name in combination.factors
        )
        for effect in sorted(expected_keys)
    }


def load_effect_envelope(
    effects_by_case: Mapping[str, Mapping[str, float]],
) -> dict[str, tuple[float, float]]:
    """Return component-wise (minimum, maximum) effects across cases."""
    if not isinstance(effects_by_case, Mapping) or not effects_by_case:
        raise ValueError("effects_by_case must be a non-empty mapping")
    values: dict[str, list[float]] = {}
    expected_keys: set[str] | None = None
    for case_name, effects in effects_by_case.items():
        if not isinstance(effects, Mapping) or not effects:
            raise ValueError(f"effects for {case_name} must be a non-empty mapping")
        keys = set(effects)
        if expected_keys is None:
            expected_keys = keys
            values = {key: [] for key in keys}
        elif keys != expected_keys:
            raise ValueError("all load cases must contain identical effect keys")
        for key, value in effects.items():
            values[key].append(_finite(f"{case_name}.{key}", value))
    assert expected_keys is not None
    return {key: (min(values[key]), max(values[key])) for key in sorted(expected_keys)}
