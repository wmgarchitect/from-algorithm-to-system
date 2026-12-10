"""The Grasshopper face, run against a stand-in for Rhino.Geometry."""

import fakes.rhino_geometry as rg
from faces.grasshopper import solve

lines, labels = solve(
    "3x7.5, 6", "2x8.1", overhang=1.5, scale=1000, rg=rg
)
print(labels)
print(lines[0].From, lines[0].To)
print(round(lines[0].Length), "mm long")
