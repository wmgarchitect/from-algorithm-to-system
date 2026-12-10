"""A stand-in for Rhino.Geometry: just enough to test a face."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Point3d:
    X: float
    Y: float
    Z: float


@dataclass(frozen=True)
class Line:
    From: Point3d
    To: Point3d

    @property
    def Length(self):
        a, b = self.From, self.To
        return (
            (a.X - b.X) ** 2 + (a.Y - b.Y) ** 2 + (a.Z - b.Z) ** 2
        ) ** 0.5
