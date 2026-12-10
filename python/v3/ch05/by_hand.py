"""Predict every line before you run it."""

from functools import reduce

xs = [3, 1, 4, 1, 5]
print(list(map(lambda x: x * 2, xs)))
print([x for x in xs if x > 1])
print(reduce(lambda a, b: a * b, xs, 1), reduce(max, [], 0))
evens = filter(lambda x: x % 2 == 0, range(7))
print(sum(evens), sum(evens))
print(list(zip(xs, xs[1:]))[-1])
print(sorted(xs, key=lambda x: -x)[:2], len(set(xs)))
