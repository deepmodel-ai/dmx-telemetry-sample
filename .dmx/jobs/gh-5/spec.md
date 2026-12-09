---
ticket: gh-5
branch: feature-gh-5-add-volume-conversions
base: main
summary: Add volume conversions
ticketing: github-issues
---

# Add volume conversions

**Ticket:** [#5](https://github.com/deepmodel-ai/dmx-telemetry-sample/issues/5)
**Type:** feature
**Branch:** feature-gh-5-add-volume-conversions
**Base:** main

---

## Context
`unitconv` converts length and mass through unit tables, plus Celsius → Fahrenheit. Issue #5 asks for a third table-based dimension: `convert_volume(value, from_unit, to_unit)` for litres (`l`), millilitres (`ml`) and US gallons (`gal`), in the same style as length and mass. Like earlier features, it exists mainly as a vehicle for a dmx-driven PR in this telemetry sample repo.

## Scope
- New `VOLUME_TO_LITRES` table in `src/unitconv/__init__.py`: `l` → 1.0, `ml` → 0.001, `gal` → 3.785411784 (exact US liquid gallon).
- New `convert_volume(value: float, from_unit: str, to_unit: str) -> float` using `_factor(VOLUME_TO_LITRES, unit, "volume")`, so unknown units raise the existing `ValueError` format.
- Tests in `tests/test_unitconv.py` for `convert_volume`, including an unknown-unit case.
- CLI: add `(VOLUME_TO_LITRES, convert_volume)` to `CONVERTERS` in `src/unitconv/__main__.py`, with a volume conversion test in `tests/test_cli.py`.

## Out of Scope
- Imperial (UK) gallons, cubic metres, fluid ounces, or other volume units not named in the issue.
- Refactoring `convert_length` / `convert_mass` into a shared generic converter.
- Changes to `ci/` or the export check workflow.

## Technical Approach
- Library layer (`src/unitconv/__init__.py`) plus one `CONVERTERS` entry in `src/unitconv/__main__.py`, following the "unit tables + one formula" pattern in systemPatterns.md: table maps unit → factor to the base unit (litres), function computes `value * from_factor / to_factor` via `_factor`.
- Full type annotations and a one-line docstring, matching `convert_mass`.
- Tests are small `test_*` functions annotated `-> None`. Exact-equality asserts for `l`/`ml` cases; `pytest.approx` for gallon cases (Question 2).
- No new dependencies.

---

## Questions
<!-- Answer each question before running /dmx/plan. -->

1. Should volume also be reachable from the command line? It needs one `(VOLUME_TO_LITRES, convert_volume)` entry in `CONVERTERS` in `src/unitconv/__main__.py` plus a CLI test in `tests/test_cli.py`. Note that the CLI's unit lookup is global across dimensions, so unit names must stay distinct from length/mass units (`l`, `ml`, `gal` don't collide today).
   Answer: Yes — add it to `CONVERTERS` and cover it in `tests/test_cli.py`.

2. Gallon conversions such as `convert_volume(1, "l", "gal")` aren't exact in floating point. Keep the repo's exact-equality assert style by choosing exactly-representable cases, or use `pytest.approx` for the gallon tests?
   Answer: Use `pytest.approx` for the gallon tests.

3. Is `gal` the US liquid gallon (3.785411784 l) only, with no `us_gal`/`imp_gal` distinction?
   Answer: Yes — US liquid gallon only.
