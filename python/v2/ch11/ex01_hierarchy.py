"""A project tree built from flat records that name their parent."""

records = [
    ("site", None),
    ("Block A", "site"),
    ("Block B", "site"),
    ("A-L0", "Block A"),
    ("A-L1", "Block A"),
    ("B-L0", "Block B"),
    ("Lobby", "A-L0"),
    ("Shop", "A-L0"),
    ("Flat 1", "A-L1"),
    ("Flat 2", "A-L1"),
    ("Hall", "B-L0"),
]

children: dict[str, list[str]] = {}
root = None
for name, parent in records:
    children.setdefault(name, [])
    if parent is None:
        root = name
    else:
        children.setdefault(parent, []).append(name)


def depth_of(name: str) -> int:
    parent_of = dict(records)
    d = 0
    while parent_of[name] is not None:  # climb to the root
        name, d = parent_of[name], d + 1
    return d


if __name__ == "__main__":
    leaves = [n for n, kids in children.items() if not kids]
    print("root:", root)
    print("leaves:", leaves)
    print("children of Block A:", children["Block A"])
    print("depth of Flat 2:", depth_of("Flat 2"))
