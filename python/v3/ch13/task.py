"""Chapter 3.13 task: building levels, one core and two host faces.

The core (levels, to_feet) imports no host API. The faces receive
the host module as an argument, so tests can pass stand-ins:
inside Revit DB is Autodesk.Revit.DB, inside Rhino rg is
Rhino.Geometry.
"""


# ---- core -------------------------------------------------------
def levels(heights, names=None, base=0.0):
    """[(name, elevation in m)] from storey heights in metres: one
    more level than heights, the first at base. Names default to
    "L00", "L01", ... Elevations are rounded to 6 places.
    ValueError if a height is not above 0 or names has the wrong
    length."""
    raise NotImplementedError("Chapter 3.13 task")


def to_feet(metres):
    """Revit's internal length unit is the foot: 0.3048 m exactly."""
    raise NotImplementedError("Chapter 3.13 task")


# ---- Revit face ----------------------------------------------------
def create_levels(doc, wanted, DB):
    """Make the document's levels match wanted, [(name, metres)],
    inside one transaction named "Create levels".

    For each wanted level: if a level with that name exists (found
    with DB.FilteredElementCollector(doc).OfClass(DB.Level)) and its
    Elevation differs by more than 1e-9 ft, set its Elevation: it is
    "moved"; if it matches, it is "unchanged"; otherwise create it
    with DB.Level.Create(doc, feet), set its Name: it is "created".
    Return {"created": [...], "moved": [...], "unchanged": [...]},
    names in the order of wanted. If anything raises, roll the
    transaction back and raise the error again."""
    raise NotImplementedError("Chapter 3.13 task")


# ---- Grasshopper face ----------------------------------------------
def gh_planes(wanted, rg, scale=1000.0):
    """One horizontal plane per level: rg.Plane(origin, normal), with
    origin rg.Point3d(0, 0, metres * scale) and normal
    rg.Vector3d(0, 0, 1). scale is model units per metre."""
    raise NotImplementedError("Chapter 3.13 task")
