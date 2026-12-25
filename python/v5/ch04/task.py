"""Chapter 5.4 task: three queries an office asks every day.

All three work on an open IfcOpenShell model and count kinds of a
class, not only the class itself: "IfcWall" means every wall,
whatever subtype the exporter chose.
"""


def select(model, ifc_class, **where) -> list:
    """The instances that are a kind of ifc_class and whose
    attributes equal the given values: select(model, "IfcDoor",
    OverallWidth=1.0). A value of None matches an attribute that is
    not set. Sorted by Name, then by id; a missing Name sorts as "".
    Raise ValueError for a class the model's schema does not have,
    and for an attribute the class itself does not declare or
    inherit."""
    raise NotImplementedError("Chapter 5.4 task")


def by_storey(model, ifc_class="IfcElement") -> dict[str, list[str]]:
    """{storey name: sorted names of the elements of the class it
    contains}. Elements in no storey are listed under "(none)".
    Storeys with no such element are left out."""
    raise NotImplementedError("Chapter 5.4 task")


def typeless(model, ifc_class) -> list[str]:
    """Sorted names of the elements of the class that have no type."""
    raise NotImplementedError("Chapter 5.4 task")
