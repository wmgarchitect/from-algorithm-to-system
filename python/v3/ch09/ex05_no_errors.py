"""Define errors out of existence: a sensible answer for every input."""


def area(points):
    """Plan area of a polygon, in either direction, closed or not.
    Fewer than three distinct points enclose nothing: 0.0."""
    if len(points) > 1 and points[0] == points[-1]:
        points = points[:-1]
    if len(points) < 3:
        return 0.0
    pairs = zip(points, points[1:] + points[:1])
    return (
        abs(sum(x1 * y2 - x2 * y1 for (x1, y1), (x2, y2) in pairs)) / 2
    )


room = [(0, 0), (5, 0), (5, 4), (0, 4)]
print(area(room), area(room[::-1]), area(room + room[:1]))
print(area([(0, 0), (5, 0)]), area([]))

layers = {"A-WALL", "A-DOOR", "Defpoints"}
layers.discard("A-FURN")  # absent: nothing to do, no error
print(sorted(layers))
try:
    layers.remove("A-FURN")
except KeyError as error:
    print("remove:", repr(error))

sheets = ["A-101", "A-102"]
print(sheets[:5], sheets[5:])
