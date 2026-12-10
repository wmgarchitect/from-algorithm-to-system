"""Chapter 4.12 task: isolines by marching squares, and streamlines.

grid[j][i] is the value at (x0 + i * dx, y0 + j * dy). Inputs are
never changed.
"""


def marching_squares(grid, level, x0=0.0, y0=0.0, dx=1.0, dy=1.0):
    """Segments of the isoline value == level, cell by cell, as
    ((x, y), (x, y)) pairs. A corner is above when its value is at
    least level. Crossings are placed on cell edges by linear
    interpolation. In a saddle cell (two diagonal corners above, two
    below), the average of the four corners decides: if it is at
    least level, the two above corners are joined through the
    middle, so the segments cut off the two below corners; otherwise
    the segments cut off the two above corners."""
    raise NotImplementedError("Chapter 4.12 task")


def streamline(field, start, h: float, steps: int):
    """Points of the path that follows the vector field from start,
    by classical fourth-order Runge-Kutta with step h, at most steps
    steps: [start, p1, p2, ...]. Stop early, without adding a point,
    where the field's speed at the current point is below 1e-12."""
    raise NotImplementedError("Chapter 4.12 task")
