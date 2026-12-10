# ADR-0002: Keep the room standard in a TOML file

Date: 2026-03-09
Status: Accepted

## Context
The BIM manager owns the room standard and changes it monthly.

## Decision
The standard is a TOML file in the repository, validated on load.

## Consequences
Changes are reviewed like code. The BIM manager learns TOML basics.
