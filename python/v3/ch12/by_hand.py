"""Predict every line before you run it."""


def make():
    rules = []

    def add(x):
        rules.append(x)
        return x

    return rules, add


a, add_a = make()
b, add_b = make()
add_a(1)
add_b(2)
add_b(3)
print(a, b)


def shared(rules=[]):
    rules.append(len(rules))
    return rules


print(shared(), shared(), shared() is shared())

REG = []


def register(fn):
    REG.append(fn.__name__)


@register
def check():
    return 1


print(REG, check)
