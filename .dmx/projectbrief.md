# Project Brief

## Project

**dmx-telemetry-sample** is a small repository for trying dmx's telemetry export (`dmx report --export otlp`). Some of its PRs are made with dmx and some without, so `dmx report` has both kinds of work to compare.

The code is a tiny Python unit-conversion library, `unitconv`. It exists only to give PRs something to change.

## Primary goals

- Produce a realistic mix of dmx-driven and non-dmx PRs for `dmx report` to analyse.
- Verify in CI that the OTLP export is idempotent: every record has a stable key, and a second export sends exactly the same keys.
- Verify that every timeline entry committed under `.dmx/jobs/` is exported.

## Scope

In scope:
- `src/unitconv/` — the unit-conversion library (length, mass, volume, temperature).
- `tests/` — pytest tests for the library.
- `ci/` — the export check script and OpenTelemetry Collector config.
- `.github/workflows/dmx-export-check.yml` — the CI job that runs the export check.

Out of scope:
- A production-grade conversion library; features are added only as vehicles for PRs.
- A real telemetry setup; that lives in `examples/telemetry/` in the dmx repository.
