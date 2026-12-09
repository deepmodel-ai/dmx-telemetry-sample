# Tech Context

## Stack

- Python ≥ 3.11 (`pyproject.toml`, project `unitconv` 0.1.0).
- pytest for tests.
- uv for running tools (`uv run --with pytest pytest -q` locally; `uvx` in CI).
- GitHub Actions, Docker, and the OpenTelemetry Collector (contrib 0.165.0) for the export check.

## Key dependencies

- The library has no runtime dependencies.
- pytest is not declared in `pyproject.toml`; it is supplied at run time with `uv run --with pytest`.
- CI installs dmx with `uvx --from "$DMX"`, where `DMX` defaults to `deepmodel-dmx[otel]` from the `feature-gh-178-otlp-export` branch of the dmx repo and can be overridden by the `dmx` workflow-dispatch input.
- `ci/check_export.py` uses only the standard library.

## Dev setup

- Run tests: `uv run --with pytest pytest -q` (the configured `test_command`).
- Running tests with uv writes an untracked `uv.lock` (not git-ignored); it is not part of the repo, so don't commit it.
- Try the CLI without installing: `PYTHONPATH=src python3 -m unitconv 2 km m`.
- Run the export check locally: start the collector with `ci/collector.yaml` on port 4318, run `dmx report --export otlp` twice with `OTEL_RESOURCE_ATTRIBUTES=dmx.export_run=1|2` and `OTEL_EXPORTER_OTLP_ENDPOINT=http://localhost:4318`, then `python3 ci/check_export.py out/records.jsonl`. `dmx report` needs `GH_TOKEN` to read PRs.

## Constraints

- The export check runs only on push to `main` and manual dispatch, not on PRs.
- GitHub Actions are pinned by commit SHA.
- `.dmx/reports/` is git-ignored; timeline JSON under `.dmx/jobs/` is committed and must stay exportable.
