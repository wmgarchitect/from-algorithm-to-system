"""The core of a Dynamo Python node: give each door the hardware
set that a table assigns to its mark. Plain Python that any engine
runs; it imports nothing."""


def by_position(marks, values):
    """What wiring two lists into one node does: pair them in the
    order they arrive."""
    return list(zip(marks, values))


def by_key(marks, table):
    """Pair each mark with the value the table gives that mark.
    Returns (pairs, marks with no row, rows with no door)."""
    pairs, missing = [], []
    for mark in marks:
        if mark in table:
            pairs.append((mark, table[mark]))
        else:
            missing.append(mark)
    unused = sorted(set(table) - set(marks))
    return pairs, missing, unused


def plan(doors, table, name="Hardware Set"):
    """Changes as (element id, parameter, value) for the doors
    whose value differs from the table; doors are (id, mark, value
    now). Also the marks without a row and the rows without a door."""
    now = {
        mark: (element_id, value) for element_id, mark, value in doors
    }
    pairs, missing, unused = by_key(list(now), table)
    changes = [
        (now[mark][0], name, value)
        for mark, value in pairs
        if now[mark][1] != value
    ]
    return sorted(changes), missing, unused
