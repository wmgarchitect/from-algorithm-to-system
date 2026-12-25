"""A value lives on the type unless one element says otherwise."""

from clinic import build

m = build()
doors = {d.name: d for d in m.of("Door")}
print(
    f"{'door':6}{'type':13}{'fire_rating':>12}{'self_closing':>14}"
    f"{'undercut':>10}"
)
for mark in ("D-08", "D-11", "D-06", "D-05"):
    d = doors[mark]
    row = [
        m.prop(d, p)
        for p in ("fire_rating", "self_closing", "undercut")
    ]
    print(
        f"{mark:6}{m.type_of(d).name:13}{row[0]!r:>12}{row[1]!r:>14}"
        f"{row[2]!r:>10}   own: {d.props}"
    )

try:
    m.prop(doors["D-08"], "acoustic_rating")
except KeyError as error:
    print("no value anywhere for", error)

stored = sum(len(t.props) for t in m.types.values()) + sum(
    len(d.props) for d in m.of("Door")
)
flat = sum(len({**m.type_of(d).props, **d.props}) for d in m.of("Door"))
print(f"values stored: {stored} with types, {flat} without")
