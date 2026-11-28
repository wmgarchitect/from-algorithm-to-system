# AGENTS.md

Standing instructions for coding assistants working in this
repository. People: the README is for you.

## The project

ifc-auditor checks building models, JSON files with elements and
properties, against rules, and reports issues. Python 3.12+, no
runtime dependencies. Package in `ifc_auditor/`, tests in `tests/`.

## Commands

- Set up: `uv sync`
- All checks, as CI runs them: `uv run ruff check`,
  `uv run ruff format --check`, `uv run mypy`, `uv run pytest -q`
- Try it: `uv run ifc-auditor check models/small_office.json`

Run all checks before you report a task as done, and include
their output in your report.

## Rules

- Work only on the ticket you were given. Touch only the files it
  names or clearly needs; list every file you changed.
- Never edit or delete an existing test to make it pass. If a
  test seems wrong, stop and say why.
- Add tests for new behaviour in `tests/`, next to the related ones.
- No new dependencies, runtime or dev, without asking.
- Keep the public interface: exit codes 0, 1, 2, 3 and the CSV
  columns `element_id,rule,message` are relied on by users' scripts.
- Results go to stdout, messages and logs to stderr.
- Type hints everywhere, `mypy --strict` clean, line length 72.
- Do not touch `.github/workflows/`, `uv.lock` or the version
  number unless the ticket says so.
- Never run `git push`, `git tag` or anything that publishes.

## Style

Follow the code around you: frozen dataclasses for data, small
functions with docstrings, examples in docstrings for public
functions. Error messages name the element and the problem:
`D3: missing Width`.
