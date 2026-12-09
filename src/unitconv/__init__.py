"""Tiny unit conversions."""

LENGTH_TO_METRES = {"m": 1.0, "km": 1000.0, "cm": 0.01}


def convert_length(value: float, from_unit: str, to_unit: str) -> float:
    """Convert *value* between length units."""
    return value * LENGTH_TO_METRES[from_unit] / LENGTH_TO_METRES[to_unit]

MASS_TO_KG = {"kg": 1.0, "g": 0.001, "lb": 0.45359237}


def convert_mass(value: float, from_unit: str, to_unit: str) -> float:
    """Convert *value* between mass units."""
    return value * MASS_TO_KG[from_unit] / MASS_TO_KG[to_unit]


def celsius_to_fahrenheit(celsius: float) -> float:
    """Convert degrees Celsius to Fahrenheit."""
    return celsius * 9 / 5 + 32
