"""Room geometry and a read-only command, with no Rhino import.

The core talks to a document only through a port: an object with
the methods below. Rhino, a 3dm file and the tests each supply one.

    rooms()            -> [{"id", "name", "points"}], points open
    metres_per_unit()  -> float
"""


def area_centroid(points):
    """Signed area and area centroid (x, y) of a polygon in plan."""
    x0, y0 = points[0][0], points[0][1]
    pts = [(p[0] - x0, p[1] - y0) for p in points]
    a = cx = cy = 0.0
    for (x1, y1), (x2, y2) in zip(pts, pts[1:] + pts[:1]):
        c = x1 * y2 - x2 * y1
        a += c
        cx += (x1 + x2) * c
        cy += (y1 + y2) * c
    if abs(a) < 1e-12:
        return 0.0, (x0, y0)
    return a / 2, (x0 + cx / (3 * a), y0 + cy / (3 * a))


def report_rooms(port):
    """Name and area in m2 of every room, largest first. Reads only:
    no undo record and no redraw are needed."""
    k = port.metres_per_unit()
    rows = []
    for room in port.rooms():
        area, _ = area_centroid(room["points"])
        rows.append((room["name"] or "(unnamed)", abs(area) * k * k))
    return sorted(rows, key=lambda r: (-r[1], r[0]))


class FakePort:
    """A document in memory that records every call made to it."""

    def __init__(self, rooms, metres_per_unit=1.0):
        self._rooms, self._k = rooms, metres_per_unit
        self.calls = []

    def rooms(self):
        self.calls.append("rooms")
        return self._rooms

    def metres_per_unit(self):
        self.calls.append("metres_per_unit")
        return self._k
