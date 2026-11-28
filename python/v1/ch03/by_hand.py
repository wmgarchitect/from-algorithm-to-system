"""By hand: predict every printed line before you run this."""

levels = ["L00", "L01", "L02"]
copy_ = levels[:]
alias = levels
alias.append("L03")
print(len(levels), len(copy_))

types = ["IfcWall", "IfcDoor", "IfcWall", "IfcSlab"]
print(sorted(set(types)))
print({t: types.count(t) for t in types})

widths = {"D1": 850, "D2": 900}
print(widths.get("D3", 0) + widths["D1"])
print([w for w in widths.values() if w >= 900])
print(sorted(widths, key=widths.get, reverse=True))
print(any(w > 1000 for w in widths.values()), all([]))
