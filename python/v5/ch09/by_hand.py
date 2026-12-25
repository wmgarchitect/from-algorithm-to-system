"""Predict every line before you run it."""

from clinic_class import SYSTEM, build
from classify import code_of, lookup, path, references
from sections import SECTIONS

m = build()
e = {x.Name: x for x in m.by_type("IfcElement")}
print(path("Ss_25_30"), len(path("EF_25_10_40")))
print(code_of(e["D-01"], SYSTEM), references(e["D-01"])[0][3])
print(code_of(e["W-G6"], SYSTEM), code_of(e["S-R"], SYSTEM))
print(
    lookup(SECTIONS, "EF_25_30_25"), "|", lookup(SECTIONS, "EF_25_60")
)
print(lookup(SECTIONS, "EF_35_10_40"), "|", lookup(SECTIONS, "EF_3"))
print(lookup(SECTIONS, code_of(e["PW-15"], SYSTEM)))
