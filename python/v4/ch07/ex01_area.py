from poly import centroid, signed_area

# an L-shaped floor plate, anticlockwise, metres
plate = [(0, 0), (24, 0), (24, 10), (10, 10), (10, 30), (0, 30)]
cx, cy = centroid(plate)
print(f"area {signed_area(plate):.1f} m2, centre ({cx:.3f}, {cy:.3f})")
print(f"listed clockwise: {signed_area(plate[::-1]):.1f}")

# a core inside it, listed clockwise: its area is negative
core = [(3, 12), (3, 18), (7, 18), (7, 12)]
net = signed_area(plate) + signed_area(core)
print(f"core {signed_area(core):.1f}, net plate {net:.1f} m2")
