"""An eight-room flat as a graph: rooms are nodes, doors are edges."""

from graph import Graph

DOORS = [
    ("Entry", "Hall"),
    ("Hall", "Living"),
    ("Hall", "Kitchen"),
    ("Hall", "Bath"),
    ("Hall", "Bed 1"),
    ("Living", "Kitchen"),
    ("Living", "Balcony"),
    ("Bed 1", "Bed 2"),
]

flat = Graph()
for a, b in DOORS:
    flat.add_edge(a, b)

if __name__ == "__main__":
    print(len(flat), "rooms,", len(flat.edges()), "doors")
    for room in sorted(flat.nodes()):
        print(
            f"{room:8} degree {flat.degree(room)}: "
            f"{sorted(flat.neighbours(room))}"
        )
    total = sum(flat.degree(r) for r in flat.nodes())
    print("sum of degrees", total, "= 2 x doors")
