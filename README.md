# dmx telemetry sample

A small repository for trying [dmx](https://github.com/deepmodel-ai/dmx)'s telemetry export. Some of its PRs were made with dmx and some without, so `dmx report` has both to compare.

The code is a tiny unit-conversion library. It exists to give the PRs something to change.

## The export check

[`.github/workflows/dmx-export-check.yml`](.github/workflows/dmx-export-check.yml) runs `dmx report --export otlp` twice against an OpenTelemetry Collector started inside the job, which writes what it receives to a file. [`ci/check_export.py`](ci/check_export.py) then checks that:

- every record has a stable key, and the second export sent exactly the same keys;
- every timeline entry committed under `.dmx/jobs/` was sent.

For a real setup, see `examples/telemetry/` in the dmx repository.
