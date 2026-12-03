"""A glass sheet from the middle of an A-frame rack."""

from stack import Stack


def take_from_rack(rack: Stack, wanted: str) -> tuple[str, int]:
    aside = Stack()
    moves = 0
    while rack.peek() != wanted:
        aside.push(rack.pop())
        moves += 1
    sheet = rack.pop()
    while not aside.is_empty():
        rack.push(aside.pop())
        moves += 1
    return sheet, moves


rack = Stack()
for sheet in ["G-11", "G-12", "G-13", "G-14", "G-15"]:
    rack.push(sheet)

print(take_from_rack(rack, "G-12"))
order = []
while not rack.is_empty():
    order.append(rack.pop())
print(order)
