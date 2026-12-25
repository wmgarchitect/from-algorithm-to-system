"""The design: a row of vertical fins in front of the clinic's
south wall, as a Grasshopper definition would produce it. Rhino's
model is in millimetres; Revit's database is in feet."""

MM_PER_FOOT = 304.8


def fins(count, spacing, first=1000.0, depth=600.0, height=3000.0):
    """One dictionary for each fin: a key, where it stands along
    the wall, how far it projects and how tall it is, in mm."""
    return [
        {
            "key": f"F-{i + 1:02}",
            "x": first + i * spacing,
            "depth": depth,
            "height": height,
        }
        for i in range(count)
    ]


def to_revit(fin) -> dict:
    """The same fin as parameter values for Revit, in feet."""
    return {
        "X": fin["x"] / MM_PER_FOOT,
        "Depth": fin["depth"] / MM_PER_FOOT,
        "Height": fin["height"] / MM_PER_FOOT,
    }
