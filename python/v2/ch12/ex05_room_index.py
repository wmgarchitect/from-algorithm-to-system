"""A room index, filled in export order, queried by range."""

from avl import AVLTree

index = AVLTree()
for floor in range(1, 31):  # exported floor by floor, room by room
    for room in range(1, 201):
        index.insert(f"{floor:02d}-{room:03d}")

print(len(index), "rooms, height", index.height())

floor_7 = index.in_range("07-000", "07-999")
print("floor 7:", len(floor_7), "rooms,", floor_7[0], "to", floor_7[-1])
print("12-050 to 12-055:", index.in_range("12-050", "12-055"))
print("missing 31-001:", "31-001" in index)
