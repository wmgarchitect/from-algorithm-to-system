"""Withdrawing revisions: middle, head, tail, then an absent one."""

from linked_list import LinkedList

sheet = LinkedList()
for rev in ["Rev A", "Rev B", "Rev C", "Rev D"]:
    sheet.add_first(rev)

print("Rev B" in sheet)
sheet.remove("Rev B")
print(list(sheet))
sheet.remove("Rev D")
print(list(sheet))
sheet.remove("Rev A")
print(list(sheet))

try:
    sheet.remove("Rev X")
except ValueError as error:
    print("error:", error)
