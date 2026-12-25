"""The node's core against the stand-in document, run twice."""

import hardware
from fake_revit import Param, clinic_doc

doc = clinic_doc()
for door in doc.collect("Doors"):
    door.params["Hardware Set"] = Param("String", None)
table = {
    "D-01": "Entrance",
    "D-14": "Entrance",
    "D-06": "Fire",
    "D-08": "Fire",
    "D-11": "Fire",
    "D-02": "Privacy",
    "D-77": "Privacy",
}


def run():
    rows = [
        (d.id, d.param("Mark").value, d.param("Hardware Set").value)
        for d in doc.collect("Doors")
    ]
    changes, missing, unused = hardware.plan(rows, table)
    if changes:
        with doc.transaction("Set hardware"):
            for element_id, name, value in changes:
                doc.set(element_id, name, value)
    return [len(changes), missing, unused]


out = run()
print(
    "OUT:",
    out[0],
    "written;",
    len(out[1]),
    "doors without a row;",
    "rows without a door:",
    out[2],
)
print("OUT on a second run:", run()[0], "written; Undo list:", doc.undo)
