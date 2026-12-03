"""peek returns a reference: a mutable item can change in place."""

import copy

from stack import Stack

stack = Stack()
stack.push({"panel": "P-01", "width": 1200})

top = stack.peek()
top["width"] = 0  # changes the stored item
print(stack.peek())

safe = copy.deepcopy(stack.peek())
safe["width"] = 999  # changes only the copy
print(stack.peek())

stack.pop()
try:
    stack.pop()
except IndexError as error:
    print("error:", error)
