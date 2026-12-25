"""Boxes overlap; do the elements?"""

from bvh import overlap
from meshes import load
from narrow import clash_point
from services import build

meshes = load(build())
branch = meshes["SA-1/branch"]
print(
    "branch box from",
    tuple(round(v, 2) for v in branch.low),
    "to",
    tuple(round(v, 2) for v in branch.high),
)
for name in ("B-05", "B-06", "SP-1/drop", "LTHW-3/02", "CHW-1/02"):
    other = meshes[name]
    boxes = overlap(branch, other, 0.01)
    at = clash_point(branch, other) if boxes else None
    where = tuple(round(v, 2) for v in at) if at else "-"
    print(f"{name:11}boxes overlap: {str(boxes):6}clash at: {where}")
