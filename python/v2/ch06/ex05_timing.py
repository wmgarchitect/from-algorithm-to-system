"""Half a million pushes and pops on each implementation."""

from time import perf_counter

from stack import ListStack, Stack

N = 500_000
for cls in (Stack, ListStack):
    s = cls()
    start = perf_counter()
    for i in range(N):
        s.push(i)
    while not s.is_empty():
        s.pop()
    print(f"{cls.__name__:10} {perf_counter() - start:5.2f} s")
