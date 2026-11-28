"""Build new collections from old ones in one expression."""

doors = [
    {"id": "D1", "width": 850, "storey": "L00"},
    {"id": "D2", "width": 1000, "storey": "L00"},
    {"id": "D3", "width": 900, "storey": "L01"},
    {"id": "D4", "width": 800, "storey": "L01"},
]

narrow = [d["id"] for d in doors if d["width"] < 900]
print(narrow)

width_by_id = {d["id"]: d["width"] for d in doors}
print(width_by_id)

storeys = {d["storey"] for d in doors}
print(sorted(storeys))

in_metres = [round(d["width"] / 1000, 2) for d in doors]
print(in_metres)

pairs = [(s, d["id"]) for s in sorted(storeys)
         for d in doors if d["storey"] == s]
print(pairs)
