import math

from xform import about, apply_point, chain, fmt, rotation, translation

centre = (5.0, 5.0, 0.0)
rise, turn = 0.175, 22.5
spin = about(centre, rotation((0, 0, 1), turn))
lift = translation(0, 0, rise)
step = chain(spin, lift)  # one tread to the next

nosing = (6.2, 5.0, 0.0)  # the outer end of the first tread
m = chain()
for k in range(16):
    if k in (0, 1, 4, 8, 15):
        p = apply_point(m, nosing)
        ang = math.degrees(math.atan2(p[1] - 5, p[0] - 5)) % 360
        print(f"tread {k:2}: {fmt(p):24} at {ang:5.1f} deg")
    m = chain(m, step)

direct = chain(
    about(centre, rotation((0, 0, 1), 15 * turn)),
    translation(0, 0, 15 * rise),
)
fifteen = chain(*[step] * 15)
same = all(
    abs(a - b) < 1e-9
    for ra, rb in zip(direct, fifteen)
    for a, b in zip(ra, rb)
)
print("step applied 15 times = direct matrix:", same)
lift_first = chain(lift, spin)
print(
    "spin and lift commute:",
    all(
        abs(a - b) < 1e-12
        for ra, rb in zip(step, lift_first)
        for a, b in zip(ra, rb)
    ),
)
