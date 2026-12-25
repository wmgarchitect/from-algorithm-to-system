"""Predict every line before you run it."""

from fake_revit import Doc
from fins import fins, to_revit
from track import made, sync_by_index, sync_naive

design = fins(3, 1000.0)
print([f["key"] for f in design], design[2]["x"])
print(round(to_revit(design[0])["X"], 2), round(304.8 * 10 / 1000, 3))
doc = Doc()
sync_naive(doc, design)
sync_naive(doc, design)
print(len(made(doc)), len(doc.undo))
doc = Doc()
print(sync_by_index(doc, design)["created"], sync_by_index(doc, design))
print(sync_by_index(doc, design[1:]), [e.id for e in made(doc)])
print(round(made(doc)[0].param("X").value * 304.8))
