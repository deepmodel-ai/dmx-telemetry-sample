"""Check what two runs of `dmx report --export otlp` sent.

Reads the collector's file output (OTLP JSON, one batch per line). Each
export tagged its records with the resource attribute `dmx.export_run`.
Checks that every record has a stable key, that both exports sent the
same keys, and that every timeline entry committed under .dmx/jobs/ was
sent. Writes a summary to $GITHUB_STEP_SUMMARY when it's set.
"""

from __future__ import annotations

import json
import os
import sys
from collections import Counter
from pathlib import Path


def _value(raw: dict) -> object:
    for kind in ("stringValue", "boolValue", "doubleValue"):
        if kind in raw:
            return raw[kind]
    if "intValue" in raw:
        return int(raw["intValue"])
    if "arrayValue" in raw:
        return [_value(v) for v in raw["arrayValue"].get("values", [])]
    return None


def _attributes(items: list[dict]) -> dict[str, object]:
    return {item["key"]: _value(item.get("value", {})) for item in items}


def _key(event: str, attributes: dict[str, object]) -> str:
    if event == "dmx.transition":
        return str(attributes["dmx.id"])
    if event == "dmx.run":
        return str(attributes["dmx.task_id"])
    if event == "dmx.ticket":
        return str(attributes["dmx.ticket_key"])
    if event == "dmx.pr":
        return f"{attributes.get('vcs.repository.url')}#{attributes['dmx.pr_number']}"
    raise ValueError(f"unexpected record: {event}")


def read(path: Path) -> dict[str, Counter[tuple[str, str]]]:
    runs: dict[str, Counter[tuple[str, str]]] = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        for resource_logs in json.loads(line).get("resourceLogs", []):
            resource = _attributes(resource_logs.get("resource", {}).get("attributes", []))
            run = str(resource.get("dmx.export_run"))
            for scope in resource_logs.get("scopeLogs", []):
                for record in scope.get("logRecords", []):
                    event = record.get("eventName", "")
                    key = _key(event, _attributes(record.get("attributes", [])))
                    runs.setdefault(run, Counter())[(event, key)] += 1
    return runs


def committed_entry_ids(root: Path) -> set[str]:
    ids = set()
    for path in (root / ".dmx" / "jobs").glob("*/*.json"):
        data = json.loads(path.read_text(encoding="utf-8"))
        for entry in data.get("timeline", []) if isinstance(data, dict) else []:
            if isinstance(entry, dict) and entry.get("id"):
                ids.add(entry["id"])
    return ids


def main() -> int:
    runs = read(Path(sys.argv[1]))
    first, second = runs.get("1", Counter()), runs.get("2", Counter())
    problems = []
    if not first:
        problems.append("the first export sent nothing")
    repeated = [key for key, count in [*first.items(), *second.items()] if count > 1]
    if repeated:
        problems.append(f"{len(repeated)} keys were sent more than once in one export")
    if set(first) != set(second):
        problems.append(
            f"the exports differ: {len(set(first) - set(second))} keys only in the first, "
            f"{len(set(second) - set(first))} only in the second"
        )
    sent = {key for event, key in first if event == "dmx.transition"}
    missing = committed_entry_ids(Path.cwd()) - sent
    if missing:
        problems.append(f"{len(missing)} committed timeline entries weren't sent")

    kinds = Counter(event for event, _key in first)
    lines = [
        "## dmx export check",
        "",
        "| Record | Sent per export |",
        "|---|---|",
        *(f"| `{kind}` | {count} |" for kind, count in sorted(kinds.items())),
        "",
        f"Distinct keys: {len(set(first) | set(second))}, from {sum(first.values())} + "
        f"{sum(second.values())} records.",
        "",
        *(f"- **Problem:** {p}" for p in problems),
        "" if problems else "Both exports sent the same keys, once each. Nothing new the second time.",
    ]
    summary = "\n".join(lines) + "\n"
    print(summary)
    if os.environ.get("GITHUB_STEP_SUMMARY"):
        with open(os.environ["GITHUB_STEP_SUMMARY"], "a", encoding="utf-8") as handle:
            handle.write(summary)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
