"""Run a conversion from the shell, e.g. `python -m unitconv 2 km m`."""

from __future__ import annotations

import argparse
import sys
from collections.abc import Callable

from unitconv import (
    LENGTH_TO_METRES,
    MASS_TO_KG,
    VOLUME_TO_LITRES,
    convert_length,
    convert_mass,
    convert_volume,
)

Converter = Callable[[float, str, str], float]

CONVERTERS: tuple[tuple[dict[str, float], Converter], ...] = (
    (LENGTH_TO_METRES, convert_length),
    (MASS_TO_KG, convert_mass),
    (VOLUME_TO_LITRES, convert_volume),
)


class ConversionError(Exception):
    """A unit pair the command line can't convert."""


def converter_for(from_unit: str, to_unit: str) -> Converter:
    """Return the converter whose unit table holds both units."""
    known = {unit for table, _ in CONVERTERS for unit in table}
    unknown = [unit for unit in (from_unit, to_unit) if unit not in known]
    if unknown:
        raise ConversionError(f"unknown unit: {unknown[0]}")
    matches = [
        convert for table, convert in CONVERTERS if from_unit in table and to_unit in table
    ]
    if not matches:
        raise ConversionError(f"cannot convert {from_unit} to {to_unit}")
    return matches[0]


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="unitconv", description="Convert between units.")
    parser.add_argument("value", type=float)
    parser.add_argument("from_unit")
    parser.add_argument("to_unit")
    args = parser.parse_args(argv)
    try:
        convert = converter_for(args.from_unit, args.to_unit)
    except ConversionError as error:
        print(error, file=sys.stderr)
        return 1
    print(convert(args.value, args.from_unit, args.to_unit))
    return 0


if __name__ == "__main__":
    sys.exit(main())
