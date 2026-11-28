# ifc-auditor

Check building models against simple rules: fire ratings, door
widths, storeys, and the settings of your own project.

## Install

```
uv tool install ifc_auditor-0.15.0-py3-none-any.whl
```

or, for development, from a clone of this repository:

```
uv sync
```

## Use

```
ifc-auditor check models/small_office.json
ifc-auditor check models/small_office.json --rules models/rules.toml --report out/report.csv
ifc-auditor check models/small_office.json --format json
ifc-auditor rules --rules models/rules.toml
```

Exit codes: 0 no issues, 1 issues found, 2 wrong usage, 3 an
input could not be read.

## Rule settings

A TOML file with one table per rule:

```toml
[rules.door_width]
min_width = 850

[rules.known_storey]
storeys = ["L00", "L01"]
```

Rules: `fire_rating` (option `types`), `door_width` (`min_width`),
`storey`, `known_storey` (`storeys`, required). Any rule can be
switched off with `enabled = false`.

## Develop

```
uv run pytest
uv run mypy
uv run ruff check
```

See CHANGELOG.md for the history of changes. Coding assistants:
read AGENTS.md first.
