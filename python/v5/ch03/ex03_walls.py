"""Is a curtain wall a wall? Ask the schema, then count."""

from schema_map import ancestors, is_kind, load
from site_model import build

s = load("IFC4")
for name in ("IfcWallStandardCase", "IfcCurtainWall"):
    print(f"{name} is a kind of IfcWall: {is_kind(s, name, 'IfcWall')}")
shared = [
    a
    for a in ancestors(s, "IfcWall")
    if a in ancestors(s, "IfcCurtainWall")
]
print("nearest shared ancestor:", shared[0])

model = build()
by_name = [e for e in model if e.is_a() == "IfcWall"]
print()
print("class name equals 'IfcWall':     ", len(by_name))
print(
    "by_type('IfcWall'):              ", len(model.by_type("IfcWall"))
)
print(
    "by_type, without subtypes:       ",
    len(model.by_type("IfcWall", include_subtypes=False)),
)
print(
    "by_type('IfcCurtainWall'):       ",
    len(model.by_type("IfcCurtainWall")),
)
print(
    "by_type('IfcBuildingElement'):   ",
    len(model.by_type("IfcBuildingElement")),
)
