# ADR-0003: Run the room checker as a pyRevit button

Date: 2026-09-14
Status: Accepted
Supersedes: ADR-0001

## Context
Designers ignored the nightly email; they want feedback while
they work. Latency now matters more than deployability.

## Decision
The checker runs from a pyRevit button on the open model. The core
stays host-free, so the nightly batch can return as a second face.

## Consequences
pyRevit must be installed on every desktop. Results are immediate.
The core's speed is now a fitness function: 2 s on the largest model.
