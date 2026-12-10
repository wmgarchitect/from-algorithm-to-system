"""The levels store: a list of (code, elevation) pairs, in order."""


def make_levels(pairs):
    return sorted(pairs, key=lambda pair: pair[1])


def codes(levels):
    return [code for code, _ in levels]


def elevation_of(levels, code):
    for c, elevation in levels:
        if c == code:
            return elevation
    raise KeyError(code)


def with_level(levels, code, elevation):
    rest = [pair for pair in levels if pair[0] != code]
    return make_levels(rest + [(code, elevation)])
