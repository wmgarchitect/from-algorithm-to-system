from solar import hits_box, sun_position, sun_vector

LAT = 41.0
# a 3 m wall along the south edge of a yard, 8 m long, 0.3 m thick
wall = ((0.0, -0.3, 0.0), (8.0, 0.0, 3.0))
points = {
    "1 m north of the wall": (4.0, 1.0, 0.0),
    "4 m north": (4.0, 4.0, 0.0),
    "8 m north": (4.0, 8.0, 0.0),
}
for name, day in (("21 Jun", 172), ("21 Mar", 80), ("21 Dec", 355)):
    alt, az = sun_position(LAT, day, 12)
    sun = sun_vector(alt, az)
    lit = [
        "sun" if not hits_box(p, sun, wall) else "shade"
        for p in points.values()
    ]
    print(f"{name} noon, sun at {alt:4.1f} deg: " + ", ".join(lit))
print("points:", ", ".join(points))
