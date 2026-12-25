"""The design in Rhino's millimetres, and in Revit's feet."""

from fins import fins, to_revit

design = fins(4, 1200.0)
for fin in design:
    r = to_revit(fin)
    print(
        f"{fin['key']}  x {fin['x']:6.0f} mm = {r['X']:7.4f} ft"
        f"   height {fin['height']:.0f} mm = {r['Height']:.4f} ft"
    )
print(
    "a fin sent to Revit without converting would stand",
    f"{design[0]['x'] * 0.3048:.0f} m along the wall",
)
