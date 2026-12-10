"""Revit face, for a pyRevit button. Revit's internal unit is the foot,
whatever the project shows, so every length is converted here."""

from gridcore import axes, grid_lines, parse_spacing

FOOT = 0.3048  # metres, exactly


def ft(metres):
    return metres / FOOT


def create_grids(doc, x, y, overhang=1.0, DB=None):
    if DB is None:  # inside Revit; tests pass a stand-in
        from Autodesk.Revit import DB
    lines = grid_lines(
        axes(parse_spacing(x), "numbers"),
        axes(parse_spacing(y), "letters"),
        overhang,
    )
    t = DB.Transaction(doc, "Create structural grid")
    t.Start()
    try:
        for ln in lines:
            (x1, y1), (x2, y2) = ln["start"], ln["end"]
            curve = DB.Line.CreateBound(
                DB.XYZ(ft(x1), ft(y1), 0), DB.XYZ(ft(x2), ft(y2), 0)
            )
            grid = DB.Grid.Create(doc, curve)
            grid.Name = ln["label"]
        t.Commit()
    except Exception:
        t.RollBack()
        raise
    return [ln["label"] for ln in lines]
