"""This volume's patterns as a small language: each one names the
smaller patterns that complete it."""

SMALLER = {
    "ONION": ["PORTS AND ADAPTERS", "HOST FACES", "RULES AS DATA"],
    "PORTS AND ADAPTERS": ["ADAPTER", "DEPENDENCY INJECTION", "FAKE"],
    "HOST FACES": ["ADAPTER", "UNITS AT THE EDGE", "FAKE"],
    "RULES AS DATA": ["INTERPRETER", "SCHEMA", "LAYERED SETTINGS"],
    "PLUG-IN REGISTRY": ["REGISTRY", "STRATEGY", "DEPENDENCY ORDER"],
    "UNDO AS A LOG": ["COMMAND", "MEMENTO"],
    "DEEP MODULE": ["FACADE", "DEFAULTS DOWN"],
    "NESTED MODEL": ["COMPOSITE", "PATH UPDATE"],
}
CHAPTER = {
    "ONION": "3.10",
    "PORTS AND ADAPTERS": "3.10",
    "HOST FACES": "3.13",
    "RULES AS DATA": "3.11",
    "PLUG-IN REGISTRY": "3.12",
    "UNDO AS A LOG": "3.5",
    "DEEP MODULE": "3.9",
    "NESTED MODEL": "3.6",
    "STRATEGY": "3.4",
    "INTERPRETER": "3.11",
    "COMMAND": "3.14",
    "COMPOSITE": "3.14",
    "FAKE": "3.10",
    "UNITS AT THE EDGE": "3.13",
    "ADAPTER": "3.10",
}


def completes(pattern):
    """Every pattern needed, at any depth, to build this one."""
    found = []
    for child in SMALLER.get(pattern, []):
        for p in [child, *completes(child)]:
            if p not in found:
                found.append(p)
    return found


def larger(pattern):
    """The patterns this one helps to complete."""
    return sorted(p for p, kids in SMALLER.items() if pattern in kids)


def depth(pattern):
    """0 for a pattern nothing contains; deeper means smaller."""
    parents = larger(pattern)
    return 0 if not parents else 1 + max(depth(p) for p in parents)
