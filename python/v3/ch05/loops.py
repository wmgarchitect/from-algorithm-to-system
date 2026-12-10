"""The three loop shapes, each with its varying body passed in."""


def my_map(items, f):
    result = []
    for item in items:
        result.append(f(item))
    return result


def my_filter(items, keep):
    result = []
    for item in items:
        if keep(item):
            result.append(item)
    return result


def my_reduce(items, init, combine):
    acc = init
    for item in items:
        acc = combine(acc, item)
    return acc
