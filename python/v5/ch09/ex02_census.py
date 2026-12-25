"""Every element by its code, and the codes checked against the
published table."""

from collections import Counter

from clinic_class import SYSTEM, build
from classify import code_of
from uniclass import EF

model = build()
elements = model.by_type("IfcElement")
count = Counter(code_of(e, SYSTEM) for e in elements)
for code, n in sorted(count.items(), key=lambda kv: str(kv[0])):
    if code is None:
        title = "no code"
    else:
        title = EF.get(code, "NOT IN THE TABLE")
    print(f"{str(code):13}{n:3}  {title}")
missing = sorted(e.Name for e in elements if code_of(e, SYSTEM) is None)
print("no code:", ", ".join(missing))
