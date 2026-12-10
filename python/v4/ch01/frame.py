"""A frame: an origin and three perpendicular unit axes (4.1)."""

from __future__ import annotations

from dataclasses import dataclass

from vec import Pt, Vec, cross, dot, length, unit

EPS = 1e-9


@dataclass(frozen=True)
class Frame:
    origin: Pt
    x: Vec
    y: Vec
    z: Vec

    @classmethod
    def from_points(cls, origin: Pt, on_x: Pt, in_plane: Pt) -> Frame:
        """x towards on_x; y in the plane of the three points, on
        the side of in_plane; z = x cross y, so right-handed."""
        x = unit(on_x - origin)
        w = in_plane - origin
        y_raw = w - x * dot(w, x)  # Gram-Schmidt: remove the x part
        if length(y_raw) < EPS:
            raise ValueError("the three points are on one line")
        y = unit(y_raw)
        return cls(origin, x, y, cross(x, y))

    def to_local(self, p: Pt) -> Pt:
        """World point to coordinates measured along the axes."""
        d = p - self.origin
        return Pt(dot(d, self.x), dot(d, self.y), dot(d, self.z))

    def to_world(self, q: Pt) -> Pt:
        """Local coordinates back to a world point."""
        return self.origin + self.x * q.x + self.y * q.y + self.z * q.z


WORLD = Frame(Pt(0, 0, 0), Vec(1, 0, 0), Vec(0, 1, 0), Vec(0, 0, 1))
