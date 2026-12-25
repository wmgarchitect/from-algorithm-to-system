"""A placement is a frame inside another frame, and so on up."""

from clinic_geom import build
from placement import chain

model = build()
room = next(
    s for s in model.by_type("IfcSpace") if s.Name == "Reception"
)

for link in chain(room.ObjectPlacement):
    placed = link.PlacesObject[0]
    axes = link.RelativePlacement
    turn = (
        axes.RefDirection.DirectionRatios if axes.RefDirection else "-"
    )
    print(
        f"#{link.id():<4}{placed.is_a():18}{placed.Name:10}"
        f"{str(axes.Location.Coordinates):17}{turn}"
    )
