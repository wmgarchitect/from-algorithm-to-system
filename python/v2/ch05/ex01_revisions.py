"""A drawing's revision log, built from either end."""

from linked_list import LinkedList

sheet = LinkedList()
for rev in ["Rev A", "Rev B", "Rev C", "Rev D"]:
    sheet.add_first(rev)
print(list(sheet))
print("current:", sheet.first())

history = LinkedList()
for rev in ["Rev A", "Rev B", "Rev C", "Rev D"]:
    history.add_last(rev)
print(list(history))
