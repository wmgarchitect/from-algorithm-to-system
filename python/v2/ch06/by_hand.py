"""By hand: predict every line this script prints, then run it."""

from bag import Bag
from stack import Stack

s = Stack()
for code in ["A-101", "A-102", "A-103"]:
    s.push(code)
print(s.pop(), s.peek(), len(s))
s.push("A-104")
print([s.pop() for _ in range(len(s))])

b = Bag()
for kind in "ABC":
    b.insert(kind)
print(list(b), sorted(b))
