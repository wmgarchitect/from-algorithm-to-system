# Changelog

All notable changes to ifc-auditor. The format follows Keep a
Changelog, and the project uses semantic versioning. Before 1.0,
a breaking change raises the minor number.

## [0.15.0] - 2026-12-05

### Added

- `ifc-auditor check --format json` writes the report as JSON on
  standard output, for other programs to read.
- `format_json` in the library.
- `AGENTS.md`: standing instructions for coding assistants.

## [0.14.0] - 2026-11-28

### Added

- Continuous integration on Linux and Windows, Python 3.12 and 3.13.
- Releases built and published from version tags.
- Examples in docstrings, run as tests.

## [0.13.0] - 2026-11-21

### Breaking changes

- The command line has subcommands: `ifc-auditor check MODEL`.
- Exit codes changed: 1 now means issues were found, 3 means an
  input could not be read.

### Added

- Rule settings from a TOML file with `--rules`.
- `ifc-auditor rules` lists the rules that would run.

## [0.12.0] - 2026-11-14

### Added

- Logging, with `-v` and `-vv` for more detail.

## [0.11.0] - 2026-11-07

### Added

- Installable package with an `ifc-auditor` command.

## [0.10.0] - 2026-10-31

### Added

- `--version` option.
