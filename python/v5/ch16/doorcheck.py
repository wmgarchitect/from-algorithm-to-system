"""Flag fire doors that do not close themselves, in the model
itself, where the people who can fix them will see it.

This module is the core of a pyRevit button. It imports nothing
and is written in the plain Python that every engine pyRevit can
run understands: no f-strings, no type hints, no dataclasses.
"""

FLAG = "CHECK F1: fire door does not close itself"


def _value(doc, element, name):
    p = element.param(name)
    if p is None:
        kind = doc.get(element.type_id)
        p = kind.param(name) if kind is not None else None
    return None if p is None else p.value


def failing(doc):
    """The doors that have a fire rating and do not close."""
    out = []
    for door in doc.collect("Doors"):
        rated = _value(doc, door, "Fire Rating")
        if rated and _value(doc, door, "Self Closing") == 0:
            out.append(door)
    return out


def plan(doc):
    """The changes that would bring the Comments of all doors into
    line with the check, as (element id, parameter, value): the
    flag on doors that fail and do not have it, None on doors that
    have it and no longer fail. Nothing for doors already right."""
    bad = set(d.id for d in failing(doc))
    changes = []
    for door in doc.collect("Doors"):
        now = _value(doc, door, "Comments")
        if door.id in bad and now != FLAG:
            changes.append((door.id, "Comments", FLAG))
        elif door.id not in bad and now == FLAG:
            changes.append((door.id, "Comments", None))
    return sorted(changes)


def apply(doc, changes, title):
    """Make the changes in one transaction, which is one line in
    the Undo list. No changes, no transaction."""
    if not changes:
        return 0
    with doc.transaction(title):
        for element_id, name, value in changes:
            doc.set(element_id, name, value)
    return len(changes)
