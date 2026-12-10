"""Chapter 3.15 task: tools for a log of architecture decisions.

An ADR is Markdown text in this form:

    # ADR-0003: Run the room checker as a pyRevit button

    Date: 2026-09-14
    Status: Accepted
    Supersedes: ADR-0001, ADR-0002

    ## Context
    ...
    ## Decision
    ...
    ## Consequences
    ...

The Supersedes line is optional. The status is one of Proposed,
Accepted, Deprecated, or "Superseded by ADR-nnnn".
"""

REQUIRED = ("Context", "Decision", "Consequences")


def parse_adr(text: str) -> dict:
    """{"number": int, "title": str, "date": str,
        "status": "proposed" | "accepted" | "deprecated" |
                  "superseded" | the status as written if unknown,
        "superseded_by": [int], "supersedes": [int],
        "sections": {heading: text stripped}}.
    Lines outside sections other than Date, Status and Supersedes
    are ignored. ValueError if the first line is not an ADR title."""
    raise NotImplementedError("Chapter 3.15 task")


def problems(adrs: list[dict]) -> list[str]:
    """Everything wrong with a log, in this order, each list sorted:
      f"ADR-{n:04}: duplicate number"
      f"ADR-{n:04}: missing section {name}"   (for each of REQUIRED)
      f"ADR-{n:04}: unknown status {status!r}"
      f"ADR-{n:04}: links to unknown ADR-{m:04}"
      f"ADR-{n:04}: superseded but says by whom nowhere"
    The last is for a superseded ADR that no ADR supersedes and
    that names no successor itself."""
    raise NotImplementedError("Chapter 3.15 task")


def current(adrs: list[dict]) -> list[int]:
    """Numbers of the decisions in force, sorted: accepted ADRs that
    no accepted ADR supersedes. A link counts from either side: "A
    supersedes B" written in A, or "superseded by A" written in B."""
    raise NotImplementedError("Chapter 3.15 task")


def index(adrs: list[dict]) -> list[str]:
    """A Markdown table, by number: header "| ADR | Title | Status |",
    separator "|---|---|---|", then f"| {n:04} | {title} | {Status} |"
    with the status capitalised, and "Superseded by NNNN" spelled out
    for superseded ones."""
    raise NotImplementedError("Chapter 3.15 task")
