"""A small model shared by the examples of this chapter."""

ELEMENTS = [
    {"id": "W-01", "kind": "wall", "fire": "EI60", "thick": 200},
    {"id": "W-02", "kind": "wall", "fire": None, "thick": 90},
    {"id": "D-01", "kind": "door", "width": 800, "fire": "EI30"},
    {"id": "B-01", "kind": "beam", "depth": 450, "span": 9.0},
    {"id": "B-02", "kind": "beam", "depth": 300, "span": 7.2},
    {"id": "X-01", "kind": "duct", "size": None},
]
