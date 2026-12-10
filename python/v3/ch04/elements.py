"""A small model shared by the examples of this chapter."""

MODEL = [
    {
        "guid": "W-01",
        "type": "Wall",
        "storey": "L1",
        "props": {"FireRating": "EI60", "IsExternal": True},
    },
    {
        "guid": "W-02",
        "type": "Wall",
        "storey": "L1",
        "props": {"IsExternal": False},
    },
    {
        "guid": "D-01",
        "type": "Door",
        "storey": None,
        "props": {"FireRating": "EI30"},
    },
]
