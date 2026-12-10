from frame import Frame
from vec import Pt, Vec, cross, dot


def triple(a: Vec, b: Vec, c: Vec) -> float:
    """a . (b x c): the signed volume of the box on a, b, c."""
    return dot(a, cross(b, c))


built = Frame.from_points(Pt(0, 0, 0), Pt(1, 0, 0), Pt(0, 1, 0))
mirror = Frame(built.origin, built.x, built.y, -built.z)
print("built:   ", triple(built.x, built.y, built.z))
print("mirrored:", triple(mirror.x, mirror.y, mirror.z))

# both frames convert there and back without complaint
p = Pt(2, 3, 4)
for name, f in (("built", built), ("mirrored", mirror)):
    q = f.to_local(p)
    print(f"{name:9}", q, f.to_world(q) == p)

# the same number measures a box, and its sign is the order
w, d, h = Vec(3, 0, 0), Vec(0, 2, 0), Vec(0, 0, 4)
print("box w, d, h:", triple(w, d, h))
print("box d, w, h:", triple(d, w, h))
