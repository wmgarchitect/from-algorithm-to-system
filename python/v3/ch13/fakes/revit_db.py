"""A stand-in for Autodesk.Revit.DB that records what it is asked."""

from dataclasses import dataclass, field


@dataclass(frozen=True)
class XYZ:
    X: float
    Y: float
    Z: float


@dataclass(frozen=True)
class _Line:
    start: XYZ
    end: XYZ


class Line:
    @staticmethod
    def CreateBound(a, b):
        if a == b:
            raise ValueError("curve length is too short")
        return _Line(a, b)


@dataclass
class Document:
    elements: list = field(default_factory=list)
    log: list = field(default_factory=list)
    open_transaction: bool = False


@dataclass
class _Grid:
    curve: _Line
    Name: str = ""


class Grid:
    @staticmethod
    def Create(doc, curve):
        if not doc.open_transaction:
            raise RuntimeError("modification outside a transaction")
        grid = _Grid(curve)
        doc.elements.append(grid)
        return grid


class Transaction:
    def __init__(self, doc, name):
        self.doc, self.name = doc, name

    def Start(self):
        self.doc.open_transaction = True
        self.mark = len(self.doc.elements)
        self.doc.log.append(f"start {self.name!r}")

    def Commit(self):
        self.doc.open_transaction = False
        self.doc.log.append("commit")

    def RollBack(self):
        del self.doc.elements[self.mark :]
        self.doc.open_transaction = False
        self.doc.log.append("rollback")
