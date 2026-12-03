"""A directed graph: which site tasks must finish before which."""

from graph import Graph

BEFORE = [
    ("excavate", "footings"),
    ("footings", "slab"),
    ("slab", "frame"),
    ("frame", "roof"),
    ("frame", "facade"),
    ("roof", "fit-out"),
    ("facade", "fit-out"),
    ("services", "fit-out"),
]

plan = Graph(directed=True)
for first, then in BEFORE:
    plan.add_edge(first, then)

if __name__ == "__main__":
    waits_for = {t: 0 for t in plan.nodes()}
    for _, then in BEFORE:
        waits_for[then] += 1  # in-degree: tasks that must come first

    starts = sorted(t for t, k in waits_for.items() if k == 0)
    ends = sorted(t for t in plan.nodes() if plan.degree(t) == 0)
    print("can start at once:", starts)
    print("nothing depends on:", ends)
    print(
        "fit-out waits for",
        waits_for["fit-out"],
        "tasks;",
        "frame unlocks",
        sorted(plan.neighbours("frame")),
    )
