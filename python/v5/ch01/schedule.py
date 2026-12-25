"""A door schedule: one line per type, with the exceptions listed."""

from collections import defaultdict

COLUMNS = ("width", "fire_rating", "self_closing")


def by_type(model, category="Door"):
    """{type name: [elements]} in order of type name."""
    groups = defaultdict(list)
    for e in model.of(category):
        groups[model.type_of(e).name].append(e)
    return dict(sorted(groups.items()))


def exceptions(model, category="Door"):
    """(mark, property, type value, own value) for every element that
    sets a property its type sets differently."""
    out = []
    for e in model.of(category):
        t = model.type_of(e)
        for name, own in e.props.items():
            if name in t.props and t.props[name] != own:
                out.append((e.name, name, t.props[name], own))
    return out
