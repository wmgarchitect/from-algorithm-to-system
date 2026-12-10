"""Chapter 4.1 task: frames for facade and roof panels.

Points and vectors are 3-tuples of floats; lists are accepted as
input and never changed. A frame is a Frame(origin, x, y, z) whose
fields are 3-tuples.
"""

from typing import NamedTuple

Vec3 = tuple[float, float, float]


class Frame(NamedTuple):
    origin: Vec3
    x: Vec3
    y: Vec3
    z: Vec3


def frame_from_normal(origin, normal, up=(0.0, 0.0, 1.0)) -> Frame:
    """A right-handed frame on a panel. z is `normal` made unit
    length. x is horizontal: the unit vector along up x z, which
    runs to the right for someone facing the panel. y = z x x and
    points up the panel. When z is parallel to `up` (a flat panel),
    x is world x (1, 0, 0). Raise ValueError for a zero normal."""
    raise NotImplementedError("Chapter 4.1 task")


def to_local(frame: Frame, p) -> Vec3:
    """World point to coordinates measured along the frame's axes."""
    raise NotImplementedError("Chapter 4.1 task")


def to_world(frame: Frame, q) -> Vec3:
    """Local coordinates back to a world point."""
    raise NotImplementedError("Chapter 4.1 task")


def remap(p, src: Frame, dst: Frame) -> Vec3:
    """The world point whose coordinates in dst are those that p
    has in src: what Rhino's Orient does to every point."""
    raise NotImplementedError("Chapter 4.1 task")


def is_orthonormal(frame: Frame, tol: float = 1e-9) -> bool:
    """Axes of length 1, pairwise perpendicular, within tol."""
    raise NotImplementedError("Chapter 4.1 task")


def is_right_handed(frame: Frame, tol: float = 1e-9) -> bool:
    """True when x . (y x z) is 1 within tol."""
    raise NotImplementedError("Chapter 4.1 task")
