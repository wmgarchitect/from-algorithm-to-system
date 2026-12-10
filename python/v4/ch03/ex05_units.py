METRES = {"mm": 0.001, "cm": 0.01, "m": 1.0, "in": 0.0254, "ft": 0.3048}


def convert(value: float, src: str, dst: str) -> float:
    return value * METRES[src] / METRES[dst]


# the same tolerance number means very different things
for unit in ("mm", "m", "ft"):
    mm = convert(0.001, unit, "mm")
    print(f"tolerance 0.001 in a {unit:2} model = {mm:g} mm")

# a 3600 mm wall pasted into a metre document without scaling
print(f"3600 read as metres: {convert(3600, 'm', 'mm') / 1e6:g} km")
print(f"3600 mm in metres:   {convert(3600, 'mm', 'm'):g} m")
