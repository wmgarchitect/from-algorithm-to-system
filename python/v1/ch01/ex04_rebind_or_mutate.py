"""Rebinding a name versus changing an object."""

storey_height = 3.2
before = id(storey_height)
storey_height += 0.3                 # floats are immutable
print(round(storey_height, 2), id(storey_height) == before)

layers = ["A-WALL", "A-DOOR"]
before = id(layers)
layers += ["A-GLAZ"]                 # lists change in place
print(layers, id(layers) == before)

grid = ("A", "B")
before = id(grid)
grid += ("C",)                       # tuples build a new tuple
print(grid, id(grid) == before)
