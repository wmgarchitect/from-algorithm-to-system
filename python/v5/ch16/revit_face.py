"""The face of the chapter for a real Revit document, used by the
pyRevit button. Not run by the book's tests: see the checklist.

It adds the two writing operations to the reading face of chapter
5.15: set a parameter, and open a transaction."""

from contextlib import contextmanager

from Autodesk.Revit.DB import (  # noqa: I001
    BuiltInCategory,
    ElementId,
    FilteredElementCollector,
    StorageType,
    Transaction,
)

CATEGORIES = {"Doors": BuiltInCategory.OST_Doors}


def _number(element_id):
    if hasattr(element_id, "Value"):
        return element_id.Value
    return element_id.IntegerValue


class RevitParam(object):
    def __init__(self, p):
        self.read_only = p.IsReadOnly
        if not p.HasValue:
            self.value = None
        elif p.StorageType == StorageType.Integer:
            self.value = p.AsInteger()
        elif p.StorageType == StorageType.Double:
            self.value = p.AsDouble()
        elif p.StorageType == StorageType.ElementId:
            self.value = _number(p.AsElementId())
        else:
            self.value = p.AsString() or None


class RevitElement(object):
    def __init__(self, e):
        self._e = e
        self.id = _number(e.Id)
        self.type_id = _number(e.GetTypeId())

    def param(self, name):
        p = self._e.LookupParameter(name)
        return None if p is None else RevitParam(p)


class RevitDoc(object):
    def __init__(self, doc):
        self._doc = doc

    def get(self, element_id):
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

    @contextmanager
    def transaction(self, name):
        t = Transaction(self._doc, name)
        t.Start()
        try:
            yield
        except Exception:
            t.RollBack()
            raise
        else:
            t.Commit()

    def set(self, element_id, name, value):
        e = self._doc.GetElement(ElementId(element_id))
        e.LookupParameter(name).Set(value or "")
