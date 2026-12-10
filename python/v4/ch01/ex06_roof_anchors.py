from frame import Frame
from vec import Pt, Vec, angle, length

# three points surveyed on a mono-pitch roof (building coordinates)
eave_start = Pt(20.000, 10.000, 6.000)
eave_end = Pt(29.021, 13.283, 6.002)
ridge = Pt(18.762, 13.405, 7.691)
ridge_end = Pt(27.782, 16.688, 7.705)  # a fourth point, to check

roof = Frame.from_points(eave_start, eave_end, ridge)
print(f"pitch:        {angle(roof.z, Vec(0, 0, 1)):.1f} deg")
print(f"eave length:  {length(eave_end - eave_start):.3f} m")
print(f"slope length: {roof.to_local(ridge).y:.3f} m")
off = roof.to_local(ridge_end).z
print(f"fourth point off the plane: {off * 1000:.0f} mm")

# anchors set out on the roof: u along the eave, v up the slope
along = [0.5, 3.3, 6.1, 8.9]
up = [0.6, 3.2]
print(" u    v      x       y      z")
worst = 0.0
for v in up:
    for u in along:
        q = Pt(u, v, 0.0)
        p = roof.to_world(q)
        back = roof.to_local(p)
        worst = max(worst, length(back - q))
        print(f"{u:3} {v:4}  {p.x:7.3f} {p.y:7.3f} {p.z:6.3f}")
print("round trip within 1e-9 m:", worst < 1e-9)
