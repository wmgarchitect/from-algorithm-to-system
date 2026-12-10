"""Predict every line before you run it."""


def twice(f, x):
    return f(f(x))


def add(n):
    return lambda x: x + n


def tag(text):
    return "[" + text + "]"


print(twice(add(10), 1), twice(tag, "W-01"))

makers = []
for n in [1, 2, 3]:
    makers.append(lambda x: x * n)
print([m(10) for m in makers])

makers = [add(n) for n in [1, 2, 3]]
print([m(10) for m in makers])

f = add
print(f(5)(5), f.__name__, add(5).__name__)
