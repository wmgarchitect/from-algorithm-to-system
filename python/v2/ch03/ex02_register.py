"""A panel register with room for four panels."""

from fixed_array import FixedArray

reg = FixedArray(4)
for panel_id in ["P-07", "P-02", "P-11", "P-05"]:
    reg.add(panel_id)

reg.remove_at(1)
reg.for_each(print)
print(len(reg), reg.index_of("P-11"), reg.index_of("P-99"))

reg.add("P-20")
try:
    reg.add("P-21")
except ValueError as error:
    print("refused:", error)
