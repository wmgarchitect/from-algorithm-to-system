"""Where remembering by position fails: one fin removed from the
middle of the row."""

from fake_revit import Doc
from fins import fins, to_revit
from track import made, sync_by_index

doc = Doc()
design = fins(6, 1500.0)
sync_by_index(doc, design)
key_of = {round(to_revit(f)["X"], 6): f["key"] for f in design}


def who(doc):
    return {
        e.id: key_of[round(e.param("X").value, 6)] for e in made(doc)
    }


before = who(doc)
# the engineer hangs a sign on the wall that is fin F-05
sign_on = next(i for i, k in before.items() if k == "F-05")
without_third = [f for f in design if f["key"] != "F-03"]
report = sync_by_index(doc, without_third)
after = who(doc)
print(report)
for element_id in sorted(before):
    print(
        element_id,
        "was",
        before[element_id],
        "and is now",
        after.get(element_id, "deleted"),
    )
print("the sign for F-05 is on the wall that is now", after[sign_on])
