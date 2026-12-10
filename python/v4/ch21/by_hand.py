"""Predict every line before you run it."""

from solar import day_length, hits_box, sun_position

print(round(sun_position(0.0, 80, 12)[0]))
print(sun_position(41.0, 172, 12)[1])
print(round(day_length(0.0, 172), 1))
print(day_length(80.0, 172), day_length(80.0, 355))
box = ((0, 0, 0), (1, 1, 1))
print(
    hits_box((0.5, 0.5, -1), (0, 0, 1), box),
    hits_box((0.5, 0.5, -1), (0, 0, -1), box),
    hits_box((2, 0.5, 0.5), (-1, 0, 0), box),
)
