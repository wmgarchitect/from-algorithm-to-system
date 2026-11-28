"""Return when the answer is known; return two values as a tuple."""


def door_issue(width, min_width=900):
    """Return a message if the door is too narrow, else None."""
    if width >= min_width:
        return None
    shortfall = min_width - width
    return f"door is {shortfall} mm too narrow"


def lowest_and_highest(elevations):
    """Return the lowest and the highest elevation as a pair."""
    return min(elevations), max(elevations)


print(door_issue(1000))
print(door_issue(850))
low, high = lowest_and_highest([3200, 0, 9600, 6400])
print(low, high)
print(lowest_and_highest([3200, 0]))
