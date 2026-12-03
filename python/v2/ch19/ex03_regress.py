"""Fabrication hours for a new panel: the mean of similar panels."""

from knn import min_max, nearest, scale

# (area m2, openings, curved 0/1) -> hours in the workshop
DONE = [
    ((2.4, 0, 0), 3.0),
    ((2.6, 1, 0), 4.5),
    ((3.1, 0, 0), 3.5),
    ((2.2, 0, 1), 7.0),
    ((3.0, 1, 1), 9.5),
    ((1.8, 0, 0), 2.5),
    ((2.9, 2, 0), 6.0),
    ((2.5, 0, 1), 7.5),
    ((3.4, 1, 0), 5.0),
]
new_panel = (2.7, 1, 0)

features = [f for f, _ in DONE]
ranges = min_max(features)
scaled = [scale(f, ranges) for f in features]
for k in (1, 3, 5):
    near = nearest(scaled, scale(new_panel, ranges), k)
    hours = [DONE[i][1] for i in near]
    print(f"k={k}: neighbours {hours} -> {sum(hours) / k:.1f} h")
