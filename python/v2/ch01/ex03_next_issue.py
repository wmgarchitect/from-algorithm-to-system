"""One question, three containers, three answers."""

arrived = [
    (2, "Wall W-031: IsExternal is missing"),
    (3, "Space 2.07: typo in the name"),
    (1, "Door D-12: FireRating is missing"),
    (3, "Slab S-04: Description is empty"),
]

as_stack = list(arrived)
as_queue = list(arrived)
by_priority = list(arrived)

print("stack    ->", as_stack.pop()[1])
print("queue    ->", as_queue.pop(0)[1])

worst = min(by_priority)
by_priority.remove(worst)
print("priority ->", worst[1])
