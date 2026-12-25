"""A code is a path: count the elements under every node."""

from collections import Counter

from clinic_class import SYSTEM, build
from classify import code_of, path
from uniclass import EF

model = build()
under = Counter()
for e in model.by_type("IfcElement"):
    code = code_of(e, SYSTEM)
    if code in EF:
        under.update(path(code)[1:])

print(path("EF_25_30_25"))
for code in sorted(under):
    depth = code.count("_") - 1
    print(f"{'  ' * depth + code:17}{EF[code]:34}{under[code]:3}")
