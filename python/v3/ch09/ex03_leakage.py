"""Leaked knowledge: two functions that know the column order."""

OLD = "Name,Number,Area\nLiving,1.01,28.0\nKitchen,1.02,11.5\n"
NEW = (
    "Name,Level,Number,Area\nLiving,1,1.01,28.0\nKitchen,1,1.02,11.5\n"
)


# leaky: every function knows where each column is
def rows_of(text):
    return [line.split(",") for line in text.splitlines()[1:]]


def total_leaky(rows):
    return sum(float(r[2]) for r in rows)


def names_leaky(rows):
    return [r[0] for r in rows]


# hidden: one function knows the format; the rest know rooms
def read_rooms(text):
    header, *lines = text.splitlines()
    keys = header.split(",")
    return [dict(zip(keys, line.split(","))) for line in lines]


def total_area(rooms):
    return sum(float(room["Area"]) for room in rooms)


for text in (OLD, NEW):
    print(total_leaky(rows_of(text)), total_area(read_rooms(text)))
