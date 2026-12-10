"""From near-identical functions to update."""

space = {"name": " office 2.03 ", "area": 18.46, "height": 2.84}


def dict_set(d, key, value):
    new_d = dict(d)
    new_d[key] = value
    return new_d


def round_field(space, field):
    return dict_set(space, field, round(space[field], 1))


def strip_field(space, field):
    return dict_set(space, field, space[field].strip())


def update(d, key, modify):
    value = d[key]  # get
    new_value = modify(value)  # modify
    return dict_set(d, key, new_value)  # set


def round1(x):
    return round(x, 1)


def clean_text(s):
    return s.strip().upper()


print(round_field(space, "area") == update(space, "area", round1))
print(update(space, "name", clean_text))
print(space)
space = update(space, "area", round1)
space = update(space, "name", clean_text)
print(update(space, "height", lambda h: h + 0.1))
