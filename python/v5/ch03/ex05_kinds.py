"""One model, three questions, three different counts of 'walls'."""

from kinds import kind_table
from site_model import build

model = build()
for cls, predefined, n in kind_table(model, "IfcBuildingElement"):
    print(f"{n:2}  {cls:21}{predefined}")

walls = model.by_type("IfcWall")
curtain = model.by_type("IfcCurtainWall")
print()
print("wall schedule (IfcWall and its subtypes):", len(walls))
print(
    "vertical enclosure (walls and curtain walls):",
    len(walls) + len(curtain),
)
print(
    "partitions to price:",
    sum(1 for w in walls if w.PredefinedType == "PARTITIONING"),
)
