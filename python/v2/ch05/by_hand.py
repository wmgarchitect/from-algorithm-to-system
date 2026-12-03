"""By hand: predict every line this script prints, then run it."""

from doubly import DoublyLinkedList
from linked_list import LinkedList

log = LinkedList()
for code in ["A", "B", "C"]:
    log.add_first(code)
log.add_last("D")
print(list(log))
log.remove("C")
log.reverse()
print(list(log), log.first())

floors = DoublyLinkedList()
for name in ["GF", "L1", "L2"]:
    floors.add_first(name)
floors.insert_after("L1", "M1")
floors.remove("L2")
print(list(floors.backward()))
