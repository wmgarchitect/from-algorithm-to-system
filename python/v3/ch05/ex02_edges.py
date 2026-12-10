"""The tools at their edges, and reduce as the general one."""

from loops import my_filter, my_map, my_reduce

print(my_map([], str), my_filter([], bool), my_reduce([], 0, max))
widths = [1.2, 0.9, 1.37]
print(my_map(widths, lambda w: w) == widths)
print(my_map(widths, lambda w: w) is widths)
print(my_filter(widths, lambda w: False))


def map_by_reduce(items, f):
    return my_reduce(items, [], lambda acc, x: acc + [f(x)])


def filter_by_reduce(items, keep):
    return my_reduce(
        items, [], lambda acc, x: acc + [x] if keep(x) else acc
    )


print(map_by_reduce(widths, lambda w: round(w * 1000)))
print(filter_by_reduce(widths, lambda w: w >= 1.0))
