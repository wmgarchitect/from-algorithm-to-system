"""Two lists into one node: three lacings, three results."""

from lacing import cross, longest, shortest


def label(mark, hardware):
    return f"{mark}:{hardware}"


marks = ["D-01", "D-02", "D-03", "D-04"]
sets = ["A", "B"]
print("shortest:", shortest(label, marks, sets))
print("longest: ", longest(label, marks, sets))
for row in cross(label, marks, sets):
    print("cross:   ", row)
print("cross, inputs swapped:")
for row in cross(lambda h, m: label(m, h), sets, marks):
    print("         ", row)
