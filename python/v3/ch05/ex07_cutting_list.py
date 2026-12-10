"""The cutting list for a small roof."""

from cutting import STOCK, roles, schedule, with_splice_flag
from members import MEMBERS

checked = [with_splice_flag(m) for m in MEMBERS]
long_ones = [m["id"] for m in checked if m["spliced"]]
print("longer than", STOCK, "m:", long_ones)
for section, count, total, bars in schedule(MEMBERS):
    print(f"{section:<7} {count:>2} pcs {total:6.2f} m {bars:>2} bars")
print(dict(roles(MEMBERS)))
print(sum(row[3] for row in schedule(MEMBERS)), "bars in all")
