"""Class attributes are shared by every instance; beware lists."""


class Wall:
    default_rating = "REI60"
    notes = []

    def __init__(self, wall_id):
        self.id = wall_id


w1, w2 = Wall("W1"), Wall("W2")
print(w1.default_rating, w2.default_rating)
w1.default_rating = "REI90"
print(w1.default_rating, w2.default_rating, Wall.default_rating)
w1.notes.append("cracked plaster")
print(w2.notes)
print(sorted(vars(w1)), sorted(vars(w2)))
