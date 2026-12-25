"""Predict every line before you run it."""

import uuid


def code(errors, new, still_open, strict=False):
    if errors:
        return 2
    return 1 if new + (still_open if strict else 0) else 0


print(code(0, 0, 0), code(0, 0, 5), code(0, 0, 5, strict=True))
print(code(1, 0, 0), code(1, 3, 0), code(0, 3, 0))
END = b"END-ISO-10303-21;"
data = b"ISO-10303-21;\nDATA;\n#1=IFCDOOR();\nENDSEC;\n" + END + b"\n"
print(END in data[-64:], END in data[:-10][-64:], len(END))
space = uuid.UUID(int=7)
first = uuid.uuid5(space, "R1/door-12")
print(
    first == uuid.uuid5(space, "R1/door-12"),
    first == uuid.uuid5(space, "R1/door-13"),
    uuid.uuid4() == uuid.uuid4(),
)
print(max(["2027-03-08", "2027-03-10", "2027-03-9"]))
