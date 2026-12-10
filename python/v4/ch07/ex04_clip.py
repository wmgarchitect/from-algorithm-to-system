from poly import clip, signed_area

# a proposed footprint, and the plot's buildable zone (convex)
footprint = [(2, -3), (22, -3), (22, 14), (2, 14)]
zone = [(0, 0), (20, 0), (26, 12), (4, 16)]
inside = clip(footprint, zone)
print("footprint inside the zone:")
for x, y in inside:
    print(f"  ({x:.2f}, {y:.2f})")
print(
    f"area {signed_area(footprint):.1f} -> {signed_area(inside):.1f} m2"
)
