"""A list keeps order: index it, slice it, change it in place."""

storeys = ["L00", "L01", "L02"]
storeys.append("L03")
storeys.insert(0, "B01")
print(storeys)
print(storeys[0], storeys[-1], len(storeys))
print(storeys[1:3], storeys[::2])

upper = storeys[2:]
upper.append("ROOF")
print(storeys[-1], upper[-1])

storeys.extend(["L04", "L05"])
storeys.remove("B01")
print(storeys)
