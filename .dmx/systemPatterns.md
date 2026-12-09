# System Patterns

## Architecture

A single-package Python repo with a `src/` layout, plus a separate CI tool:

- `src/unitconv/__init__.py` — the whole library in one module.
- `src/unitconv/__main__.py` — the command line (`python -m unitconv VALUE FROM TO`). `CONVERTERS` pairs each unit table with its `convert_*` function, so a new table-based dimension needs one entry there to reach the CLI. Unknown units and cross-dimension pairs exit 1 with a one-line stderr message; a bad number is argparse's usage error (exit 2).
- `tests/test_unitconv.py` — pytest tests; `pyproject.toml` sets `pythonpath = ["src"]` so tests import `unitconv` without installing it.
- `ci/check_export.py` — standalone stdlib-only script that reads the collector's OTLP JSON file output.
- `ci/collector.yaml` — OpenTelemetry Collector config: OTLP/HTTP receiver on 4318 → file exporter at `/out/records.jsonl`, logs pipeline only.

The library and the CI check are independent; the check reads `.dmx/jobs/*/*.json` and the export, never the library.

## Key patterns

- **Unit tables + one formula.** Each dimension is a dict mapping unit → factor to a base unit (`LENGTH_TO_METRES`, `MASS_TO_KG`), and a `convert_<dimension>(value, from_unit, to_unit)` function computes `value * table[from] / table[to]`. Non-linear conversions (temperature) are plain named functions such as `celsius_to_fahrenheit`.
- Unknown units raise `ValueError("unknown {dimension} unit '{unit}'; known units: <sorted, comma-joined>")` from the shared `_factor(table, unit, dimension)` helper; `from_unit` is checked before `to_unit`, so only the first unknown unit is named. (Previously a bare `KeyError`; changed in gh-4.)
- Full type annotations and one-line docstrings on public functions.
- Table-based dimensions today: length (`LENGTH_TO_METRES`), mass (`MASS_TO_KG`), volume (`VOLUME_TO_LITRES`, `l`/`ml`/US `gal`; added in gh-5). The CLI's unit lookup spans all tables, so unit names must be unique across dimensions.
- Tests are small `test_*` functions with `-> None` annotations and exact-equality asserts. Inexact float results (e.g. gallon conversions) use `pytest.approx`.
- `check_export.py` uses small pure helpers (`_value`, `_attributes`, `_key`) and isolates IO in `read`, `committed_entry_ids` and `main`; it returns exit code 1 on any problem.

## Component relationships

`tests/` depends on `src/unitconv`. `ci/check_export.py` depends on the collector output format and on the dmx job JSON layout (`timeline` entries with `id`). The workflow ties the collector, `dmx report`, and the check together.
