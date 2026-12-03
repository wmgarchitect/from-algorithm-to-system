"""Two teams' storeys joined into one chain, then checked."""

from doubly import DoublyLinkedList

elevation = {
    "B1": -3.6,
    "GF": 0.0,
    "L1": 4.5,
    "L2": 8.1,
    "L3": 11.7,
    "Roof": 15.3,
}

podium = DoublyLinkedList()
for name in ["B1", "GF", "L1"]:
    podium.add_last(name)
tower = DoublyLinkedList()
for name in ["L2", "L3", "Roof"]:
    tower.add_last(name)

podium.extend(tower)  # one building, O(1)
building = podium
building.insert_after("L1", "M1")
elevation["M1"] = 6.3
print(list(building.forward()))


def storey_heights(
    chain: DoublyLinkedList, elevation: dict[str, float]
) -> list[tuple[str, str, float]]:
    names = list(chain.forward())
    rows = []
    for low, high in zip(names, names[1:], strict=False):
        gap = round(elevation[high] - elevation[low], 2)
        rows.append((low, high, gap))
    return rows


for low, high, gap in storey_heights(building, elevation):
    note = "  below 2.4 m" if gap < 2.4 else ""
    print(f"{low:>4} -> {high:<4} {gap:4.1f} m{note}")

print(list(building.backward()))
print(list(tower.forward()))
