"""The stand-in for a Revit document from chapters 5.15 and 5.16,
now able to create and delete elements, inside a transaction like
every other change."""

import copy
from contextlib import contextmanager
from dataclasses import dataclass, field

FOOT = 0.3048
INVALID = -1


@dataclass
class Param:
    storage: str  # "Double", "Integer", "String" or "ElementId"
    value: object  # None when the parameter has no value
    read_only: bool = False


@dataclass
class Element:
    id: int
    unique_id: str
    category: str
    name: str
    type_id: int = INVALID
    params: dict = field(default_factory=dict)
    is_type: bool = False

    def param(self, name):
        """The parameter of this element with this name, or None.
        It does not look on the type: Revit does not either."""
        return self.params.get(name)


class ModificationOutsideTransaction(Exception):
    """What Revit raises when code changes a document without an
    open transaction."""


class ReadOnlyParameter(Exception):
    pass


class Doc:
    def __init__(self):
        self._elements = {}
        self._next = 1000
        self._open = None
        self.undo = []  # the names in Revit's Undo list

    @contextmanager
    def transaction(self, name):
        """Open a transaction: commit on leaving the block, roll
        everything back if the block raises."""
        if self._open is not None:
            raise RuntimeError("a transaction is already open")
        before = copy.deepcopy(self._elements)
        self._open = name
        try:
            yield
        except BaseException:
            self._elements = before
            raise
        else:
            self.undo.append(name)
        finally:
            self._open = None

    def create(self, category, name, **values):
        """A new element with these parameter values; returns its id."""
        if self._open is None:
            raise ModificationOutsideTransaction("create")
        params = {
            k: Param("String" if isinstance(v, str) else "Double", v)
            for k, v in values.items()
        }
        return self.add(category, name, **params).id

    def delete(self, element_id):
        if self._open is None:
            raise ModificationOutsideTransaction("delete")
        del self._elements[element_id]

    def set(self, element_id, name, value):
        """Change a parameter of an element, as Parameter.Set does."""
        if self._open is None:
            raise ModificationOutsideTransaction(name)
        p = self._elements[element_id].params[name]
        if p.read_only:
            raise ReadOnlyParameter(name)
        p.value = value

    def add(
        self, category, name, type_id=INVALID, is_type=False, **params
    ):
        self._next += 1
        unique = f"8f1c2b6e-clinic-{self._next:08x}"
        e = Element(
            self._next,
            unique,
            category,
            name,
            type_id,
            dict(params),
            is_type,
        )
        self._elements[e.id] = e
        return e

    def get(self, element_id):
        return self._elements.get(element_id)

    def collect(self, category, types=False):
        return [
            e
            for e in self._elements.values()
            if e.category == category and e.is_type == types
        ]


# fmt: off
DOOR_TYPES = {  # name: width m, fire rating
    "Single 900": (0.9, None), "Access 1000": (1.0, None),
    "Fire 1000": (1.0, "EI 30"), "Fire 1000 EI60": (1.0, "EI 60"),
    "Double 1800": (1.8, None),
}
DOORS = [  # mark, type, level, closes itself
    ("D-01", "Double 1800", "Ground", False),
    ("D-02", "Single 900", "Ground", False),
    ("D-03", "Access 1000", "Ground", False),
    ("D-04", "Access 1000", "Ground", False),
    ("D-05", "Access 1000", "Ground", False),
    ("D-06", "Fire 1000", "Ground", False),
    ("D-07", "Single 900", "Ground", False),
    ("D-08", "Fire 1000", "First", True),
    ("D-09", "Access 1000", "First", False),
    ("D-10", "Single 900", "First", False),
    ("D-11", "Fire 1000 EI60", "First", True),
    ("D-12", "Single 900", "First", False),
    ("D-13", "Single 900", "First", False),
    ("D-14", "Double 1800", "First", False),
]
ROOMS = {  # name: (level, area m2)
    "Lobby": ("Ground", 28.0), "Reception": ("Ground", 12.5),
    "Consult 1": ("Ground", 14.0), "Consult 2": ("Ground", 14.0),
    "WC": ("Ground", 4.5), "Stair G": ("Ground", 9.0),
    "Stair 1": ("First", 9.0), "Landing": ("First", 16.0),
    "Treatment": ("First", 22.0), "Staff": ("First", 12.0),
    "Store": ("First", 6.0),
}
# fmt: on


def clinic_doc() -> Doc:
    doc = Doc()
    levels = {
        name: doc.add(
            "Levels",
            name,
            Elevation=Param("Double", metres / FOOT, True),
        )
        for name, metres in (("Ground", 0.0), ("First", 3.2))
    }
    types = {}
    for name, (width, rating) in DOOR_TYPES.items():
        types[name] = doc.add(
            "Doors",
            name,
            is_type=True,
            **{
                "Width": Param("Double", width / FOOT),
                "Height": Param("Double", 2.1 / FOOT),
                "Fire Rating": Param("String", rating),
                "Type Comments": Param("String", None),
            },
        )
    for mark, type_name, level, closes in DOORS:
        doc.add(
            "Doors",
            f"Door {mark}",
            types[type_name].id,
            **{
                "Mark": Param("String", mark),
                "Level": Param("ElementId", levels[level].id),
                "Self Closing": Param("Integer", int(closes)),
                "Comments": Param("String", None),
            },
        )
    for number, (name, (level, area)) in enumerate(ROOMS.items(), 1):
        doc.add(
            "Rooms",
            name,
            **{
                "Number": Param("String", f"{number:02}"),
                "Level": Param("ElementId", levels[level].id),
                "Area": Param("Double", area / FOOT**2, True),
                "Department": Param("String", None),
            },
        )
    return doc
