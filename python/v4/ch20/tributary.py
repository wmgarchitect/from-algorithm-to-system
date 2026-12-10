"""Tributary areas of columns on a rectangular slab (4.20).

Each column carries the part of the slab that is nearer to it than
to any other column: its Voronoi cell (chapter 4.8) clipped to the
slab. Here the slab is sampled on a grid of cells and each cell goes
to its nearest column, which approaches the exact areas as the
cells shrink.
"""

import math


def tributary_areas(columns, width, depth, cell=0.25):
    """Area carried by each column, in the units of the inputs
    squared. Ties go to the column listed first."""
    nx = max(1, math.ceil(width / cell - 1e-9))
    ny = max(1, math.ceil(depth / cell - 1e-9))
    dx, dy = width / nx, depth / ny
    areas = [0.0] * len(columns)
    for i in range(nx):
        x = (i + 0.5) * dx
        for j in range(ny):
            y = (j + 0.5) * dy
            best = min(
                range(len(columns)),
                key=lambda k: (
                    (columns[k][0] - x) ** 2 + (columns[k][1] - y) ** 2
                ),
            )
            areas[best] += dx * dy
    return areas
