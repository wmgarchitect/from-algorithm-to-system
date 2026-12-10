from rooms import area_centroid

# an L-shaped studio, 6 x 5 m with a 4 x 3 m corner cut away
studio = [(0, 0), (6, 0), (6, 2), (2, 2), (2, 5), (0, 5)]
area, (cx, cy) = area_centroid(studio)
mx = sum(p[0] for p in studio) / len(studio)
my = sum(p[1] for p in studio) / len(studio)
print(f"area {area:.1f} m2")
print(f"area centroid   ({cx:.3f}, {cy:.3f})")
print(f"vertex average  ({mx:.3f}, {my:.3f})")

# the same studio with extra points along its long edge
dense = studio[:1] + [(x, 0) for x in (1, 2, 3, 4, 5)] + studio[1:]
area, (cx, cy) = area_centroid(dense)
mx = sum(p[0] for p in dense) / len(dense)
my = sum(p[1] for p in dense) / len(dense)
print(
    f"with 5 more points: centroid ({cx:.3f}, {cy:.3f}),"
    f" average ({mx:.3f}, {my:.3f})"
)
