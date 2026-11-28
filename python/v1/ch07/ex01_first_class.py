"""A class bundles data with the functions that work on it."""


class Door:
    """A door with a structural opening and a frame."""

    def __init__(self, door_id, opening_width, frame_width=50):
        self.id = door_id
        self.opening_width = opening_width
        self.frame_width = frame_width

    def clear_width(self):
        """Return the clear width between the frames, in mm."""
        return self.opening_width - 2 * self.frame_width


d1 = Door("D1", 1000)
d2 = Door("D2", 950, frame_width=40)
print(d1.id, d1.clear_width())
print(d2.id, d2.clear_width())
print(type(d1).__name__, isinstance(d1, Door))
d1.opening_width = 1100
print(d1.clear_width(), Door.clear_width(d1))
