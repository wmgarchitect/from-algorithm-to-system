"""The caller's view of a shallow module and of a deep one."""

import names_shallow as s
from names_deep import parse_drawing

name = "A-101_Rev C_GA Plan L1.pdf"
fields = s.split_fields(s.strip_extension(name))
number = s.number_field(fields)
print(
    s.discipline_of(number),
    s.sheet_of(number),
    s.revision_letter(s.revision_field(fields)),
    s.title_field(fields),
)
print(parse_drawing(name))

for other in ["S201 Rev 3 Foundations.dwg", "A-102.pdf", "notes.txt"]:
    print(f"{other:<28} {parse_drawing(other)}")
try:
    s.title_field(s.split_fields(s.strip_extension("A-102.pdf")))
except IndexError as error:
    print("shallow:", type(error).__name__, error)
