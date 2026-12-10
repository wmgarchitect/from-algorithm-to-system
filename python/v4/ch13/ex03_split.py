from rules import split

# a facade grammar: facade -> floors -> bays -> wall | window | wall
floors = split(
    16.4, [4.4, "1r", "1r", "1r", 0.8]
)  # shop, 3 upper, parapet
print("floors:", [round(h, 2) for h in floors])
bays = split(27.0, [1.5, "1r", "1r", "1r", "1r", "1r", "1r", 1.5])
print("bays:  ", [round(w, 2) for w in bays])
window = split(bays[1], ["1r", 2.4, "1r"])  # wall, window, wall
print("one upper bay, across:", [round(w, 2) for w in window])
try:
    split(3.0, [1.5, 2.4])
except ValueError as e:
    print("a bay of 3.0 m with 1.5 + 2.4:", e)
