"""Tiny unit conversions."""

LENGTH_TO_METRES = {"m": 1.0, "km": 1000.0, "cm": 0.01}


def _factor(table: dict[str, float], unit: str, dimension: str) -> float:
    """Return the factor for *unit*, or raise ValueError naming the known units."""
    if unit not in table:
        known = ", ".join(sorted(table))
        raise ValueError(f"unknown {dimension} unit '{unit}'; known units: {known}")
    return table[unit]


def convert_length(value: float, from_unit: str, to_unit: str) -> float:
    """Convert *value* between length units."""
    from_factor = _factor(LENGTH_TO_METRES, from_unit, "length")
    to_factor = _factor(LENGTH_TO_METRES, to_unit, "length")
    return value * from_factor / to_factor

MASS_TO_KG = {"kg": 1.0, "g": 0.001, "lb": 0.45359237}


def convert_mass(value: float, from_unit: str, to_unit: str) -> float:
    """Convert *value* between mass units."""
    from_factor = _factor(MASS_TO_KG, from_unit, "mass")
    to_factor = _factor(MASS_TO_KG, to_unit, "mass")
    return value * from_factor / to_factor


VOLUME_TO_LITRES = {"l": 1.0, "ml": 0.001, "gal": 3.785411784}


def convert_volume(value: float, from_unit: str, to_unit: str) -> float:
    """Convert *value* between volume units."""
    from_factor = _factor(VOLUME_TO_LITRES, from_unit, "volume")
    to_factor = _factor(VOLUME_TO_LITRES, to_unit, "volume")
    return value * from_factor / to_factor


def celsius_to_fahrenheit(celsius: float) -> float:
    """Convert degrees Celsius to Fahrenheit."""
    return celsius * 9 / 5 + 32
