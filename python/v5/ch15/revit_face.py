"""The same interface around a real Revit document. This file is
the only one in the chapter that needs Revit, and it is not run by
the book's tests: see the checklist in the chapter.

Run it in a Python environment inside Revit, such as pyRevit or
RevitPythonShell, where `doc` is the active document:

    from revit_face import RevitDoc
    from reading import door_rows
    for row in door_rows(RevitDoc(doc)):
        print(row)
"""

from Autodesk.Revit.DB import (  # noqa: I001
    BuiltInCategory,
    ElementId,
    FilteredElementCollector,
    StorageType,
)

CATEGORIES = {
    "Doors": BuiltInCategory.OST_Doors,
    "Rooms": BuiltInCategory.OST_Rooms,
    "Levels": BuiltInCategory.OST_Levels,
}


def _number(element_id):
    """An ElementId as an integer, in old and new API versions."""
    if hasattr(element_id, "Value"):
        return element_id.Value
    return element_id.IntegerValue


class RevitParam:
    def __init__(self, p):
        self.read_only = p.IsReadOnly
        self.storage = str(p.StorageType)
        if not p.HasValue:
            self.value = None
        elif p.StorageType == StorageType.Double:
            self.value = p.AsDouble()
        elif p.StorageType == StorageType.Integer:
            self.value = p.AsInteger()
        elif p.StorageType == StorageType.ElementId:
            self.value = _number(p.AsElementId())
        else:
            self.value = p.AsString()


class RevitElement:
    def __init__(self, e):
        self._e = e
        self.id = _number(e.Id)
        self.unique_id = e.UniqueId
        self.name = e.Name
        self.type_id = _number(e.GetTypeId())

    def param(self, name):
        p = self._e.LookupParameter(name)
        return None if p is None else RevitParam(p)


class RevitDoc:
    def __init__(self, doc):
        self._doc = doc

    def get(self, element_id):
        if element_id is None or element_id < 0:
            return None
        e = self._doc.GetElement(ElementId(element_id))
        return None if e is None else RevitElement(e)

    def collect(self, category, types=False):
        found = FilteredElementCollector(self._doc).OfCategory(
            CATEGORIES[category]
        )
        if types:
            found = found.WhereElementIsElementType()
        else:
            found = found.WhereElementIsNotElementType()
        return [RevitElement(e) for e in found]
