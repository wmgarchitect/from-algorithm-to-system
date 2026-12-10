"""Sun hours on the floor of a courtyard (the In practice case)."""

from solar import hits_box, sun_position, sun_vector

SIZE, THICK = 12.0, 0.3


def walls(height):
    s, t, h = SIZE, THICK, height
    return [
        ((-t, -t, 0), (s + t, 0, h)),
        ((-t, s, 0), (s + t, s + t, h)),
        ((-t, 0, 0), (0, s, h)),
        ((s, 0, 0), (s + t, s, h)),
    ]


def sun_hours(lat, day, height, step=0.25, n=12):
    """Hours of direct sun at the centre of each of n x n cells."""
    boxes = walls(height)
    rays = []
    hour = 4.0 + step / 2
    while hour < 20.0:
        alt, az = sun_position(lat, day, hour)
        if alt > 0:
            rays.append(sun_vector(alt, az))
        hour += step
    grid = []
    for j in range(n):
        row = []
        for i in range(n):
            p = ((i + 0.5) * SIZE / n, (j + 0.5) * SIZE / n, 0.0)
            lit = sum(
                1
                for r in rays
                if not any(hits_box(p, r, b) for b in boxes)
            )
            row.append(lit * step)
        grid.append(row)
    return grid
