"""A building model small enough to read in one sitting.

Three kinds of record and nothing else: element types, elements
(occurrences of a type), and relationships between elements. Every
record is found by its guid, never by its name.
"""

from dataclasses import dataclass, field


@dataclass
class ElementType:
    """What several elements share: one door type, many doors."""

    guid: str
    category: str
    name: str
    props: dict = field(default_factory=dict)


@dataclass
class Element:
    """One thing in the building: a door, a room, a storey."""

    guid: str
    category: str
    name: str
    type_guid: str | None = None
    props: dict = field(default_factory=dict)


@dataclass(frozen=True)
class Relation:
    """A named link from one element to another."""

    kind: str
    source: str
    target: str


class Model:
    def __init__(self):
        self.types: dict[str, ElementType] = {}
        self.elements: dict[str, Element] = {}
        self.relations: list[Relation] = []
        self._count = 0

    def new_guid(self) -> str:
        """A fresh identifier that says nothing about the element."""
        self._count += 1
        return f"{self._count * 2654435761 % 2**32:08x}"

    def add_type(self, category, name, **props) -> ElementType:
        t = ElementType(self.new_guid(), category, name, props)
        self.types[t.guid] = t
        return t

    def add(self, category, name, type=None, **props) -> Element:
        e = Element(
            self.new_guid(),
            category,
            name,
            type.guid if type else None,
            props,
        )
        self.elements[e.guid] = e
        return e

    def relate(self, kind, source, target) -> None:
        self.relations.append(Relation(kind, source.guid, target.guid))

    def of(self, category) -> list[Element]:
        """Every element of a category, in the order it was added."""
        return [
            e for e in self.elements.values() if e.category == category
        ]

    def type_of(self, element) -> ElementType | None:
        if element.type_guid is None:
            return None
        return self.types[element.type_guid]

    def prop(self, element, name):
        """The value of a property: the element's own if it has one,
        otherwise its type's. Raise KeyError when neither has it."""
        if name in element.props:
            return element.props[name]
        t = self.type_of(element)
        if t is not None and name in t.props:
            return t.props[name]
        raise KeyError(name)

    def targets(self, element, kind) -> list[Element]:
        """Follow relations of a kind forwards from an element."""
        return [
            self.elements[r.target]
            for r in self.relations
            if r.kind == kind and r.source == element.guid
        ]

    def sources(self, element, kind) -> list[Element]:
        """Follow relations of a kind backwards to an element."""
        return [
            self.elements[r.source]
            for r in self.relations
            if r.kind == kind and r.target == element.guid
        ]
