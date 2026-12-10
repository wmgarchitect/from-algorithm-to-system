"""Sun positions, incidence and shading from first principles (4.21).

Angles in degrees. Azimuth is measured clockwise from north. Vectors
point from the ground towards the sun: x east, y north, z up. This
module works in solar time (the sun is highest at 12:00); turning
clock time into solar time is the chapter task.
"""

import math

D = math.radians


def declination(day: int) -> float:
    """Cooper's formula: the sun's declination on a day of the year."""
    return 23.45 * math.sin(D(360 * (284 + day) / 365))


def sun_position(lat, day, solar_hour):
    """(altitude, azimuth) in degrees at a solar time."""
    dec, h = D(declination(day)), D(15 * (solar_hour - 12))
    phi = D(lat)
    s = math.sin(phi) * math.sin(dec) + math.cos(phi) * math.cos(
        dec
    ) * math.cos(h)
    alt = math.asin(max(-1.0, min(1.0, s)))
    az = math.atan2(
        math.sin(h),
        math.cos(h) * math.sin(phi) - math.tan(dec) * math.cos(phi),
    )
    return math.degrees(alt), (math.degrees(az) + 180) % 360


def sun_vector(alt, az):
    a, z = D(alt), D(az)
    return (
        math.cos(a) * math.sin(z),
        math.cos(a) * math.cos(z),
        math.sin(a),
    )


def day_length(lat, day) -> float:
    """Hours from sunrise to sunset (sun centre, no refraction)."""
    x = -math.tan(D(lat)) * math.tan(D(declination(day)))
    if x <= -1:
        return 24.0
    if x >= 1:
        return 0.0
    return 2 * math.degrees(math.acos(x)) / 15


def direct_normal(alt) -> float:
    """Clear-sky direct irradiance on a surface facing the sun, W/m2
    (the Meinel model of the atmosphere)."""
    if alt <= 0:
        return 0.0
    air_mass = 1 / math.sin(D(alt))
    return 1353 * 0.7 ** (air_mass**0.678)


def hits_box(origin, direction, box) -> bool:
    """Does the ray from origin along direction pass through the box
    ((xmin, ymin, zmin), (xmax, ymax, zmax))? The slab method."""
    lo, hi = 1e-9, math.inf
    for o, d, a, b in zip(origin, direction, box[0], box[1]):
        if abs(d) < 1e-12:
            if o < a or o > b:
                return False
            continue
        t1, t2 = (a - o) / d, (b - o) / d
        lo, hi = max(lo, min(t1, t2)), min(hi, max(t1, t2))
        if lo > hi:
            return False
    return True
