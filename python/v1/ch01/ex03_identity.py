"""Equal values, separate objects."""

wall_a = {"type": "IfcWall", "storey": "L01", "fire": "REI60"}
wall_b = {"type": "IfcWall", "storey": "L01", "fire": "REI60"}
wall_c = wall_a

print(wall_a == wall_b)    # same values
print(wall_a is wall_b)    # same object?
print(wall_a is wall_c)

wall_c["fire"] = "REI90"
print(wall_a["fire"], wall_b["fire"])

finish = None
print(finish is None)
