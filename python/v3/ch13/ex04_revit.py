"""The Revit face against a stand-in document: feet, one transaction."""

import fakes.revit_db as DB
from faces.revit import create_grids

doc = DB.Document()
names = create_grids(doc, "3x7.5, 6", "2x8.1", overhang=1.5, DB=DB)
print(names, doc.log)
grid = doc.elements[1]
print(grid.Name, grid.curve.start)
print(round(grid.curve.start.X * 0.3048, 6), "m")

doc = DB.Document()
try:
    create_grids(doc, "0", "8.1", overhang=0, DB=DB)
except ValueError as error:
    print("ValueError:", error)
print(len(doc.elements), "grids left;", doc.log)
