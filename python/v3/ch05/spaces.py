"""A small apartment block shared by the examples of this chapter."""

SPACES = [
    {"name": "Living", "storey": "L1", "area": 28.0},
    {"name": "Kitchen", "storey": "L1", "area": 11.5},
    {"name": "Bedroom", "storey": "L2", "area": 14.0},
    {"name": "Bath", "storey": "L2", "area": None},
    {"name": "Study", "storey": "L2", "area": 9.5},
]

ELEMENTS = [
    {"guid": "W-01", "type": "Wall", "storey": "L1", "rating": "EI60"},
    {"guid": "W-02", "type": "Wall", "storey": "L1", "rating": None},
    {"guid": "D-01", "type": "Door", "storey": "L1", "rating": None},
    {"guid": "W-03", "type": "Wall", "storey": "L2", "rating": None},
    {"guid": "W-04", "type": "Wall", "storey": "L2", "rating": None},
    {"guid": "S-01", "type": "Slab", "storey": "L2", "rating": "REI90"},
]
