"""Run with: python -m geometry"""
from geometry import polygon_area

l_shape = [(0, 0), (6000, 0), (6000, 3000), (3000, 3000),
           (3000, 5000), (0, 5000)]
print("L-shaped room:", polygon_area(l_shape), "m2")
