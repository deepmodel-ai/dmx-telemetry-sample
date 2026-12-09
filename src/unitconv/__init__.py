"""Tiny unit conversions."""

LENGTH_TO_METRES = {"m": 1.0, "km": 1000.0, "cm": 0.01}


def convert_length(value: float, from_unit: str, to_unit: str) -> float:
    """Convert *value* between length units."""
    return value * LENGTH_TO_METRES[from_unit] / LENGTH_TO_METRES[to_unit]
