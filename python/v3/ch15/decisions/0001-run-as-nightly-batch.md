# ADR-0001: Run the room checker as a nightly batch

Date: 2026-03-02
Status: Superseded by ADR-0003

## Context
Models are on a shared server. Designers want results, not a tool.

## Decision
A scheduled job checks every model at night and emails a report.

## Consequences
No installation on desktops. Results are up to a day old.
