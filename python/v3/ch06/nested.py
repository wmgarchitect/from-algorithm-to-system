"""Tools for changing nested data without changing it in place."""


def set_at(container, key, value):
    """A copy of a dict or a list with one item replaced."""
    new = container.copy()
    new[key] = value
    return new


def update(d, key, modify):
    return set_at(d, key, modify(d[key]))


def nested_update(d, path, modify):
    if not path:
        return modify(d)
    first, rest = path[0], path[1:]

    def go_deeper(inner):
        return nested_update(inner, rest, modify)

    return update(d, first, go_deeper)


def nested_get(d, path):
    for key in path:
        d = d[key]
    return d


def round1(x):
    return round(x, 1)


def clean_text(s):
    return s.strip().upper()
