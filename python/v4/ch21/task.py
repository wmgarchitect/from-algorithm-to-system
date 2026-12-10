"""Chapter 4.21 task: the sun's position from a date and clock time.

Follow the recipe of section 4 of the chapter (the NOAA calculation,
after Meeus). Angles are in degrees; azimuth is measured clockwise
from north, in [0, 360). Longitude is positive east, and utc_offset
is the local clock's offset from UTC in hours (+3 for Istanbul).
Refraction is ignored: altitudes are geometric.
"""


def julian_day(year, month, day, hour_utc=0.0) -> float:
    """The Julian day of a Gregorian date and UTC hour (the hour may
    be negative or above 24). Raise ValueError for years outside
    1901 to 2099, months outside 1 to 12 or days outside 1 to 31."""
    raise NotImplementedError("Chapter 4.21 task")


def declination(jd) -> float:
    """The sun's declination at Julian day jd."""
    raise NotImplementedError("Chapter 4.21 task")


def equation_of_time(jd) -> float:
    """Apparent minus mean solar time at Julian day jd, in minutes."""
    raise NotImplementedError("Chapter 4.21 task")


def sun_position(lat, lon, utc_offset, year, month, day, hour):
    """(altitude, azimuth) of the sun at a local clock hour. Raise
    ValueError when lat is outside -90 to 90 or lon outside -180 to
    180, or when the date is out of range."""
    raise NotImplementedError("Chapter 4.21 task")
