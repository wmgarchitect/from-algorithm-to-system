"""One grid in three places: do the faces agree with the core?"""

import io

import fakes.revit_db as DB
import fakes.rhino_geometry as rg
from faces.cli import main
from faces.grasshopper import solve
from faces.revit import FOOT, create_grids
from gridcore import axes, grid_lines, parse_spacing

X, Y, OVER = "3x7.5, 6", "2x8.1", 1.5
core = grid_lines(
    axes(parse_spacing(X)), axes(parse_spacing(Y), "letters"), OVER
)


def ends(start, end):
    return (
        round(start[0], 6),
        round(start[1], 6),
        round(end[0], 6),
        round(end[1], 6),
    )


want = [(ln["label"], ends(ln["start"], ln["end"])) for ln in core]

rows = io.StringIO()
main([X, Y, "--overhang", str(OVER)], out=rows)
csv_rows = [r.split(",") for r in rows.getvalue().splitlines()[1:]]
from_csv = [
    (r[0], tuple(round(float(v), 6) for v in r[1:])) for r in csv_rows
]

curves, labels = solve(X, Y, OVER, scale=1000, rg=rg)
from_gh = [
    (
        n,
        ends(
            (c.From.X / 1000, c.From.Y / 1000),
            (c.To.X / 1000, c.To.Y / 1000),
        ),
    )
    for n, c in zip(labels, curves)
]

doc = DB.Document()
create_grids(doc, X, Y, OVER, DB=DB)
from_revit = [
    (
        g.Name,
        ends(
            (g.curve.start.X * FOOT, g.curve.start.Y * FOOT),
            (g.curve.end.X * FOOT, g.curve.end.Y * FOOT),
        ),
    )
    for g in doc.elements
]

for name, got in [
    ("csv", from_csv),
    ("grasshopper", from_gh),
    ("revit", from_revit),
]:
    print(f"{name:<12} {len(got)} lines, same as core: {got == want}")
