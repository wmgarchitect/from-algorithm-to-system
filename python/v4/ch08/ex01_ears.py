from tri import area, ear_clip

room = [(0, 0), (8, 0), (8, 3), (3, 3), (3, 7), (0, 7)]
tris = ear_clip(room)
print(len(room), "corners ->", len(tris), "triangles:", tris)
total = sum(area([room[i] for i in t]) for t in tris)
print(f"triangles add up to {total} m2; the room is {area(room)} m2")
