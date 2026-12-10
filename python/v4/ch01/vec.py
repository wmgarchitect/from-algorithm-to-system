"""Points and vectors in 3D, kept apart (chapter 4.1)."""

from __future__ import annotations

import math
from dataclasses import dataclass


def _fmt(a: float) -> str:
    return f"{round(a, 3) + 0.0:g}"


@dataclass(frozen=True)
class Vec:
    """A displacement: a direction with a length."""

    x: float
    y: float
    z: float

    def __add__(self, o: Vec) -> Vec:
        return Vec(self.x + o.x, self.y + o.y, self.z + o.z)

    def __sub__(self, o: Vec) -> Vec:
        return Vec(self.x - o.x, self.y - o.y, self.z - o.z)

    def __mul__(self, k: float) -> Vec:
        return Vec(self.x * k, self.y * k, self.z * k)

    __rmul__ = __mul__

    def __neg__(self) -> Vec:
        return Vec(-self.x, -self.y, -self.z)

    def __str__(self) -> str:
        xyz = ", ".join(_fmt(c) for c in (self.x, self.y, self.z))
        return f"V({xyz})"


@dataclass(frozen=True)
class Pt:
    """A location. Points subtract to vectors and move by them."""

    x: float
    y: float
    z: float

    def __sub__(self, o):
        if isinstance(o, Pt):
            return Vec(self.x - o.x, self.y - o.y, self.z - o.z)
        if isinstance(o, Vec):
            return Pt(self.x - o.x, self.y - o.y, self.z - o.z)
        return NotImplemented

    def __add__(self, v: Vec) -> Pt:
        if not isinstance(v, Vec):
            return NotImplemented
        return Pt(self.x + v.x, self.y + v.y, self.z + v.z)

    def __str__(self) -> str:
        xyz = ", ".join(_fmt(c) for c in (self.x, self.y, self.z))
        return f"P({xyz})"


def dot(a: Vec, b: Vec) -> float:
    return a.x * b.x + a.y * b.y + a.z * b.z


def cross(a: Vec, b: Vec) -> Vec:
    return Vec(
        a.y * b.z - a.z * b.y,
        a.z * b.x - a.x * b.z,
        a.x * b.y - a.y * b.x,
    )


def length(a: Vec) -> float:
    return math.sqrt(dot(a, a))


def unit(a: Vec) -> Vec:
    n = length(a)
    if n == 0:
        raise ValueError("a zero vector has no direction")
    return a * (1 / n)


def angle(a: Vec, b: Vec) -> float:
    """Angle between two vectors in degrees, 0 to 180."""
    c = dot(a, b) / (length(a) * length(b))
    return math.degrees(math.acos(max(-1.0, min(1.0, c))))


def lerp(p: Pt, q: Pt, t: float) -> Pt:
    """The point a fraction t of the way from p to q."""
    return p + (q - p) * t
