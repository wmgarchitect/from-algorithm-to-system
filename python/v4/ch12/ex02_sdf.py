from fields import difference, sd_box, sd_circle, smooth_union, union

hall = sd_box(0, 0, 10, 6)  # a 20 x 12 m hall
court = sd_circle(6, 0, 3)  # a round courtyard cut from it
plan = difference(hall, court)
tower = sd_circle(-10, 6, 4)  # a round stair tower at a corner

for name, f in (
    ("hall minus court", plan),
    ("with tower, sharp", union(plan, tower)),
    ("with tower, blended", smooth_union(plan, tower, 2.0)),
):
    pts = [(0, 0), (6, 0), (-10, 6), (-7, 4.5), (12, 0)]
    vals = "  ".join(f"{round(f(x, y), 2) + 0.0:6.2f}" for x, y in pts)
    print(f"{name:20} {vals}")
