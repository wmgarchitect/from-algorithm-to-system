from poly import convex_hull, signed_area

# column centres of an irregular hall, from the survey
columns = [
    (0, 0), (6, -1), (12, 0), (18, 2), (3, 5), (9, 6), (15, 7),
    (20, 9), (1, 10), (7, 12), (14, 13), (19, 15), (10, 3), (5, 8),
]  # fmt: skip
hull = convex_hull(columns)
print("hull:", hull)
print(
    f"hull area {signed_area(hull):.1f} m2,"
    f" {len(columns) - len(hull)} columns inside it"
)
