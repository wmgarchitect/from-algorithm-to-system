"""A tiny module: length conversions used by other files."""
print("units: module code runs")

MM_PER_M = 1000


def m_to_mm(metres):
    """Return a length in millimetres, rounded to whole mm."""
    return round(metres * MM_PER_M)
