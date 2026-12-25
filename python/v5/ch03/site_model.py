"""A model of nine elements, built in code, to count in three ways."""

import ifcopenshell
import ifcopenshell.guid

# fmt: off
ELEMENTS = [
    # entity, name, predefined type, object type
    ("IfcWall",             "W-01", "SHEAR",        None),
    ("IfcWall",             "W-02", "USERDEFINED",  "GLAZED SCREEN"),
    ("IfcWallStandardCase", "W-03", "PARTITIONING", None),
    ("IfcWallStandardCase", "W-04", "PARTITIONING", None),
    ("IfcWallStandardCase", "W-05", "PARTITIONING", None),
    ("IfcWallStandardCase", "W-06", "NOTDEFINED",   None),
    ("IfcCurtainWall",      "CW-01", None,          None),
    ("IfcCurtainWall",      "CW-02", None,          None),
    ("IfcDoor",             "D-01", "DOOR",         None),
]
# fmt: on


def build(version="IFC4"):
    model = ifcopenshell.file(schema=version)
    for entity, name, predefined, object_type in ELEMENTS:
        model.create_entity(
            entity,
            GlobalId=ifcopenshell.guid.new(),
            Name=name,
            PredefinedType=predefined,
            ObjectType=object_type,
        )
    return model
