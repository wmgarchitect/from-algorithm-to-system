"""The levels store again: a dict from code to elevation."""


def make_levels(pairs):
    return dict(sorted(pairs, key=lambda pair: pair[1]))


def codes(levels):
    return list(levels)


def elevation_of(levels, code):
    return levels[code]


def with_level(levels, code, elevation):
    return make_levels({**levels, code: elevation}.items())
