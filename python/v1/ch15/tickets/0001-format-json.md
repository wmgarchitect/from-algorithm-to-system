# Ticket 0001: `--format json` for `ifc-auditor check`

## Why

The coordination team's dashboard collects audit results from
every project overnight. It cannot read the text report reliably.

## What

Add `--format {text,json}` to `ifc-auditor check`, default `text`.
With `json`, standard output holds exactly one JSON document:

    {"count": 2, "issues": [{"element_id": "D3", "rule": "storey",
     "message": "no storey"}, ...]}

Issue keys are the CSV report's columns, in the same order.

## Must not change

- Exit codes: 1 when issues are found, 0 when none, in both formats.
- The text output, which stays the default.
- With `--report`, the `written:` line must not break the JSON:
  send it to standard error in JSON mode.

## Done when

- The acceptance tests in `tests/test_format_json.py` pass, unchanged.
- All CI checks pass. `format_json` has a docstring with an example.
- CHANGELOG.md has the entry under a new 0.15.0 section.

## Out of scope

Other formats, JSON for `ifc-auditor rules`, the CSV report.
