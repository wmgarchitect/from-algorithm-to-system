"""A Grasshopper Python component for Rhino.Inside.Revit that
writes the fins into the open Revit document as walls. Inputs:
    count (int), spacing (float, in the Rhino document's units)
    wall_type, level (Revit elements)
Not run by the book's tests: see the checklist in the chapter.

This face follows sync_by_index. It finds its own walls again by a
text it writes into their Comments.
"""

import clr

clr.AddReference("RevitAPI")
clr.AddReference("RhinoInside.Revit")
from Autodesk.Revit.DB import (  # noqa: E402
    BuiltInParameter,
    FilteredElementCollector,
    Line,
    Transaction,
    Wall,
    XYZ,
)
from RhinoInside.Revit import Revit  # noqa: E402

from fins import fins, to_revit  # noqa: E402

TAG = "GH fins"
doc = Revit.ActiveDBDocument


def line(values):
    start = XYZ(values["X"], 0.0, 0.0)
    return Line.CreateBound(
        start, XYZ(values["X"], -values["Depth"], 0.0)
    )


def comments(wall):
    return wall.get_Parameter(
        BuiltInParameter.ALL_MODEL_INSTANCE_COMMENTS
    )


old = [
    w
    for w in FilteredElementCollector(doc).OfClass(Wall)
    if comments(w).AsString() == TAG
]
old.sort(key=lambda w: int(w.Id.ToString()))
design = [to_revit(f) for f in fins(count, spacing)]  # noqa: F821

t = Transaction(doc, "Fins")
t.Start()
try:
    for wall, values in zip(old, design):
        wall.Location.Curve = line(values)
        wall.get_Parameter(BuiltInParameter.WALL_USER_HEIGHT_PARAM).Set(
            values["Height"]
        )
    for values in design[len(old) :]:
        wall = Wall.Create(
            doc,
            line(values),
            wall_type.Id,  # noqa: F821
            level.Id,  # noqa: F821
            values["Height"],
            0.0,
            False,
            False,
        )
        comments(wall).Set(TAG)
    for wall in old[len(design) :]:
        doc.Delete(wall.Id)
    t.Commit()
except Exception:
    t.RollBack()
    raise

a = len(design)  # noqa: F841  the component's output
