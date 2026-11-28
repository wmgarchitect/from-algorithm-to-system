"""Generator expressions feed sum, any, all, min and max."""

doors = [
    {"id": "D1", "width": 850},
    {"id": "D2", "width": 1000},
    {"id": "D3", "width": 900},
]

print(sum(d["width"] for d in doors))
print(any(d["width"] < 900 for d in doors))
print(all(d["width"] >= 800 for d in doors))
print(min(doors, key=lambda d: d["width"])["id"])
print(all(d["width"] > 2000 for d in []))
print(any(d["width"] > 2000 for d in []))
