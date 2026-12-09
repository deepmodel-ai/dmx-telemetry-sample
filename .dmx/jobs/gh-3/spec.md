---
ticket: gh-3
branch: feature-gh-3-add-a-command-line-interface
base: main
summary: Add a command-line interface
ticketing: github-issues
---

# Add a command-line interface

**Ticket:** [#3](https://github.com/deepmodel-ai/dmx-telemetry-sample/issues/3)
**Type:** feature
**Branch:** feature-gh-3-add-a-command-line-interface
**Base:** main

---

## Context
`unitconv` is only usable as a Python import today. Issue #3 asks for shell access: `python -m unitconv 2 km m` prints `2000.0`. Like the earlier mass and Celsius PRs, this change exists mainly as a vehicle for a dmx-driven PR in this telemetry sample repo.

## Scope
- New `src/unitconv/__main__.py` so `python -m unitconv VALUE FROM_UNIT TO_UNIT` runs a conversion and prints the result.
- Covers the existing length (`LENGTH_TO_METRES`) and mass (`MASS_TO_KG`) units; the dimension is chosen from the units given.
- An unknown unit exits with a non-zero status and a short message on stderr.
- Units from different dimensions (e.g. `2 km kg`) exit 1 with `cannot convert km to kg`.
- Tests in a new `tests/test_cli.py` for a length conversion, a mass conversion, an unknown unit and a cross-dimension pair.

## Out of Scope
- Temperature (`celsius_to_fahrenheit`) — not a table-based conversion and not named in the issue.
- New units or dimensions.
- Packaging/installation changes beyond what `python -m` needs (e.g. a `[project.scripts]` entry point), unless answered otherwise below.
- Changes to `ci/` or the export check workflow.
- Changes to `src/unitconv/__init__.py`; the dimension lookup stays in `__main__.py`.
- Custom handling of a non-numeric value; argparse's default usage error (exit 2) is used.

## Technical Approach
- Keep `src/unitconv/__init__.py` as the library; put the CLI in `src/unitconv/__main__.py`, importing the unit tables and `convert_*` functions.
- Small pure helpers (e.g. pick the converter for a unit pair from the tables, format the result) with IO isolated in a `main(argv: list[str] | None = None) -> int` function, mirroring how `ci/check_export.py` separates pure helpers from `main`.
- Parse arguments with stdlib `argparse` (no new dependencies — the library has none).
- Print the float with `print()` so `2 km m` gives `2000.0`.
- Unknown units: the library raises `KeyError` from the table lookup; the CLI catches the "no table contains this unit" case and returns exit code 1 with a message such as `unknown unit: xyz`.
- Tests call `main([...])` directly and use `capsys`, with `-> None` annotations and exact-equality asserts per existing test style; `pythonpath = ["src"]` already makes `unitconv` importable.

---

## Questions
<!-- Answer each question before running /dmx/plan. -->

1. When the two units are both known but belong to different dimensions (e.g. `2 km kg`), should that also be a non-zero exit with a short message (e.g. `cannot convert km to kg`), distinct from the unknown-unit message?
   Answer: Yes. Exit 1 with the message `cannot convert km to kg`.

2. Should an invalid number (e.g. `abc km m`) be handled with a custom message, or is argparse's default usage error (exit code 2) acceptable?
   Answer: argparse's default usage error is fine.

3. Output format: is plain `print(result)` (Python float repr, e.g. `2000.0`, `0.45359237`) the required format, or should results be rounded/formatted?
   Answer: Plain `print(result)`.

4. Should the unit lookup that picks the dimension live in `__main__.py`, or be added to the library in `__init__.py` as a public helper (e.g. `convert(value, from_unit, to_unit)`) that the CLI calls?
   Answer: Keep it in `__main__.py`; don't change `__init__.py`.

5. Should the tests go in the existing `tests/test_unitconv.py` or a new `tests/test_cli.py`?
   Answer: A new `tests/test_cli.py`.
