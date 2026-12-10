"""Grasshopper face, for a Python 3 script component in Rhino 8.

Inputs: x (str), y (str), overhang (float), scale (float: model
units per metre, 1000 in a millimetre model). Outputs: lines,
labels. The component's own script is three lines:

    from faces.grasshopper import solve
    lines, labels = solve(x, y, overhang, scale)
"""

from gridcore import axes, grid_lines, parse_spacing


def solve(x, y, overhang=1.0, scale=1000.0, rg=None):
    if rg is None:  # inside Rhino; tests pass a stand-in
        import Rhino.Geometry as rg
    lines = grid_lines(
        axes(parse_spacing(x), "numbers"),
        axes(parse_spacing(y), "letters"),
        overhang,
    )
    curves = [
        rg.Line(
            rg.Point3d(
                ln["start"][0] * scale, ln["start"][1] * scale, 0
            ),
            rg.Point3d(ln["end"][0] * scale, ln["end"][1] * scale, 0),
        )
        for ln in lines
    ]
    return curves, [ln["label"] for ln in lines]
