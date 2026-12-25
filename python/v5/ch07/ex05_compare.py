"""Every space: the declared area and level against the geometry."""

from clinic_geom import build
from compare import findings, space_rows

rows = space_rows(build())
print(
    f"{'space':11}{'storey':8}{'declared':>9}{'measured':>9}"
    f"{'level':>7}{'bottom':>8}"
)
for r in rows:
    print(
        f"{r['space']:11}{r['storey']:8}{r['declared']:9.1f}"
        f"{r['measured']:9.1f}{r['level']:7.2f}{r['bottom']:8.2f}"
    )
print(
    f"declared {sum(r['declared'] for r in rows):.1f} m2, "
    f"measured {sum(r['measured'] for r in rows):.1f} m2"
)
for line in findings(rows):
    print("check:", line)
