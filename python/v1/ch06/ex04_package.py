"""A package is a folder of modules with an __init__.py."""
import geometry
from geometry.area import polygon_area
from geometry.units import mm_to_m

office = [(0, 0), (4200, 0), (4200, 5000), (0, 5000)]
print(geometry.polygon_area(office), polygon_area(office))
print(mm_to_m(850))
print(geometry.__all__)
print(geometry.area.__name__, geometry.__name__)
