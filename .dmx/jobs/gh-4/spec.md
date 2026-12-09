---
ticket: gh-4
branch: bug-gh-4-raise-a-clear-error-for-unknown-units
base: main
summary: Raise a clear error for unknown units
ticketing: github-issues
---

# Raise a clear error for unknown units

**Ticket:** [#4](https://github.com/deepmodel-ai/dmx-telemetry-sample/issues/4)
**Type:** bug
**Branch:** bug-gh-4-raise-a-clear-error-for-unknown-units
**Base:** main

---

## Context
Observed: `convert_length(1, "mi", "m")` raises a bare `KeyError: 'mi'` from the unit-table lookup in `src/unitconv/__init__.py`; `convert_mass` behaves the same.
Expected: an unknown unit raises a `ValueError` whose message names the unknown unit and lists the units that are known for that dimension.

## Scope
- `src/unitconv/__init__.py`: validate `from_unit` and `to_unit` in `convert_length` (against `LENGTH_TO_METRES`) and `convert_mass` (against `MASS_TO_KG`) and raise `ValueError` naming the unknown unit and listing the known ones.
- `tests/test_unitconv.py`: tests for an unknown `from_unit` and an unknown `to_unit` in both functions, asserting the exception type and message content.

## Out of Scope
- Adding new units (e.g. `mi`) — the example in the issue is only an illustration.
- Temperature functions (`celsius_to_fahrenheit`) — they take no unit argument.
- A custom exception class or unit-name normalisation (case, aliases, whitespace).
- The CLI work on `feature-gh-3-add-a-command-line-interface`.

## Technical Approach
- Library layer only: `src/unitconv/__init__.py`, which follows the "unit tables + one formula" pattern (`systemPatterns.md`).
- Add one small pure helper shared by both converters, e.g. `_factor(table: dict[str, float], unit: str, dimension: str) -> float`, that returns `table[unit]` or raises `ValueError`. Both `convert_*` functions keep their single-formula shape and call the helper for each unit.
- Keep full type annotations and one-line docstrings; no new dependencies (the library has none).
- Tests follow the existing style: small `test_*` functions annotated `-> None`, using `pytest.raises(ValueError, match=...)`.
- Update `systemPatterns.md` ("Unknown units raise `KeyError`…") when the change is promoted at commit/PR time.

---

## Questions
<!-- Answer each question before running /dmx/plan. -->

1. What exact message format should the `ValueError` use — e.g. `Unknown length unit 'mi'; known units: cm, km, m` — and should the known units be sorted alphabetically or listed in table order?
   Answer: `unknown length unit 'mi'; known units: cm, km, m` — known units sorted alphabetically.

2. Should the error be a plain `ValueError`, or a subclass that also inherits `KeyError` so callers already catching `KeyError` keep working?
   Answer: A plain `ValueError`.

3. When both `from_unit` and `to_unit` are unknown, should the error name only the first one checked (`from_unit`) or both?
   Answer: Only the first unknown one (`from_unit` is checked first).

4. Should the message name the dimension ("length" / "mass") so a unit valid in another dimension (e.g. `"kg"` passed to `convert_length`) is clearly explained?
   Answer: Yes, as in the wording in answer 1 (`unknown mass unit ...` for `convert_mass`).
