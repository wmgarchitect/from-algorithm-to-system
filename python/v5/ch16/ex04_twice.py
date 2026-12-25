"""The button, pressed three times."""

import doorcheck
from fake_revit import clinic_doc

doc = clinic_doc()


def press():
    changes = doorcheck.plan(doc)
    done = doorcheck.apply(doc, changes, "Flag fire doors")
    flagged = [
        d.param("Mark").value
        for d in doc.collect("Doors")
        if d.param("Comments").value == doorcheck.FLAG
    ]
    print(
        len(doorcheck.failing(doc)),
        "fail,",
        done,
        "changed,",
        "flagged:",
        flagged,
        "Undo:",
        len(doc.undo),
    )


press()
press()
door = next(
    d for d in doc.collect("Doors") if d.param("Mark").value == "D-06"
)
with doc.transaction("Add closer"):
    doc.set(door.id, "Self Closing", 1)
press()
press()
