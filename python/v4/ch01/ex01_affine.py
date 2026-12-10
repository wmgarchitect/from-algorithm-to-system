from vec import Pt, Vec, lerp

door = Pt(4.0, 0.0, 0.0)
window = Pt(10.0, 0.0, 1.2)
step = window - door
print("window - door  =", step)
print("door + step    =", door + step)
print("halfway        =", lerp(door, window, 0.5))

# move the site origin: the points change, the vector does not
shift = Vec(1000.0, 500.0, 0.0)
moved = (window + shift) - (door + shift)
print("after the move =", moved, moved == step)

# a room's centre: average the differences, not the points
room = [Pt(0, 0, 0), Pt(6, 0, 0), Pt(6, 4, 0), Pt(0, 4, 0)]
total = Vec(0, 0, 0)
for corner in room:
    total = total + (corner - room[0])
print("centre         =", room[0] + total * (1 / len(room)))

try:
    door + window
except TypeError as err:
    print("door + window  ->", err)
