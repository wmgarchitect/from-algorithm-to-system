"""The application: one use case, written against the ports."""

from domain import findings


def check_storey(storey, rooms, factors, report):
    """Fetch, decide, deliver. Returns the number of findings."""
    found = findings(rooms.rooms(storey), factors.factors())
    report.write([f"{storey}: {len(found)} findings", *found])
    return len(found)
