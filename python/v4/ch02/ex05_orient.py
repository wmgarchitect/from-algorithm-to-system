import math

from xform import apply_point, chain, fmt


def frame_matrix(o, x, y, z):
    """The matrix that takes frame coordinates to world: the axes
    and the origin are its columns."""
    cols = (x, y, z, o)
    rows = [[cols[j][i] for j in range(4)] for i in range(3)]
    return tuple(map(tuple, rows)) + ((0.0, 0.0, 0.0, 1.0),)


def rigid_inverse(m):
    """Inverse of a frame matrix with unit, perpendicular axes:
    transpose the axes, and send the origin back."""
    r = [[m[j][i] for j in range(3)] for i in range(3)]
    t = [-sum(r[i][k] * m[k][3] for k in range(3)) for i in range(3)]
    rows = [r[i] + [t[i]] for i in range(3)]
    return tuple(map(tuple, rows)) + ((0.0, 0.0, 0.0, 1.0),)


# a window block, drawn in a library file around base point (100, 0, 0):
# x along the wall, y up, z out of the wall
x, y, z = (1, 0, 0), (0, 1, 0), (0, 0, 1)
src = frame_matrix((100, 0, 0), x, y, z)
window = [(100.0, 0, 0), (101.2, 0, 0), (101.2, 1.5, 0), (100, 1.5, 0)]

# a wall at 30 degrees in plan, sill at 0.9 m
c, s = math.cos(math.radians(30)), math.sin(math.radians(30))
dst = frame_matrix((12.0, 4.0, 0.9), (c, s, 0), (0, 0, 1), (s, -c, 0))

orient = chain(rigid_inverse(src), dst)
for p in window:
    print(fmt(p), "->", fmt(apply_point(orient, p)))
