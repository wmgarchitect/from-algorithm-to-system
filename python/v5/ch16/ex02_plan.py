"""Decide first, change second: the plan is data."""

import doorcheck
from fake_revit import clinic_doc

doc = clinic_doc()
mark = {d.id: d.param("Mark").value for d in doc.collect("Doors")}
print("failing:", [mark[d.id] for d in doorcheck.failing(doc)])
changes = doorcheck.plan(doc)
for element_id, name, value in changes:
    print(mark[element_id], name, "->", repr(value))
print("the document has not been touched; Undo list:", doc.undo)
print("applied:", doorcheck.apply(doc, changes, "Flag fire doors"))
print("Undo list:", doc.undo)
