from .units import mm_to_m


def polygon_area(points_mm):
    """Return the area in m2 of a simple polygon given in mm."""
    total = 0
    for (x1, y1), (x2, y2) in zip(points_mm,
                                  points_mm[1:] + points_mm[:1]):
        total += x1 * y2 - x2 * y1
    return round(abs(total) / 2 * mm_to_m(1) * mm_to_m(1), 3)
