"""The clinic's elements by cost section."""

from clinic_class import SYSTEM, build
from report import by_section
from sections import SECTIONS
from uniclass import EF

model = build()
count, problems = by_section(model, SYSTEM, SECTIONS, EF)
for section, n in sorted(count.items()):
    print(f"{section:33}{n:3}")
placed = sum(count.values())
print(f"placed {placed} of {len(model.by_type('IfcElement'))}")
for name, reason in problems:
    print(f"  {name:10}{reason}")
