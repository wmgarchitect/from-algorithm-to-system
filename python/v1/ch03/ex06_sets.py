"""Sets: uniqueness, fast membership and set algebra."""

ids = ["W1", "W2", "D1", "W2", "S1", "D1"]
unique = set(ids)
print(len(ids), len(unique))

seen, repeated = set(), set()
for element_id in ids:
    if element_id in seen:
        repeated.add(element_id)
    seen.add(element_id)
print(sorted(repeated))

required = {"FireRating", "Width", "Height", "IsExternal"}
present = {"Width", "Height", "Manufacturer"}
print(sorted(required - present))
print(sorted(required & present))
print(sorted(present - required))
print(sorted(required | present))
