# Product Context

## Why this exists

dmx records each ticket's loop timeline under `.dmx/jobs/` and can export ticket, PR, run and transition records over OTLP with `dmx report --export otlp`. This repo gives that export a real history to read — PRs with and without dmx — and a CI check that the export is stable and complete.

## How it works

1. PRs change the `unitconv` library (e.g. adding mass conversions, Celsius to Fahrenheit). Some are made through dmx loops, which commit timeline JSON under `.dmx/jobs/`.
2. On push to `main` (or manual dispatch with a chosen dmx pip requirement), the `dmx export check` workflow:
   - starts an OpenTelemetry Collector in Docker that writes received logs to `out/records.jsonl`;
   - runs `dmx report --export otlp` twice, tagging each run with resource attribute `dmx.export_run=1|2`;
   - runs `ci/check_export.py`, which fails if the first export sent nothing, any key was sent twice in one export, the two exports' key sets differ, or a committed timeline entry wasn't sent. It writes a summary table to the job summary.

Record keys used by the check: `dmx.transition` → `dmx.id`, `dmx.run` → `dmx.task_id`, `dmx.ticket` → `dmx.ticket_key`, `dmx.pr` → `vcs.repository.url#dmx.pr_number`.

## Who uses it

dmx developers testing the telemetry export, and anyone evaluating `dmx report` against a small, known repository.
