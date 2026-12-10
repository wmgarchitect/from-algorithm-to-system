"""An office standard for CAD layer names, in layers."""

DISCIPLINES = ["A", "S", "M", "E"]


# parts: how a name is built
def parts_of(name):
    return name.split("-")


def discipline_of(name):
    return parts_of(name)[0]


def depth_of(name):
    return len(parts_of(name))


# checks: one fact each
def is_upper(name):
    return name == name.upper()


def known_discipline(name):
    return discipline_of(name) in DISCIPLINES


def valid_depth(name):
    return 2 <= depth_of(name) <= 3


# the standard: which checks, in what words
CHECKS = [
    (is_upper, "not uppercase"),
    (known_discipline, "unknown discipline"),
    (valid_depth, "bad depth"),
]


def problems_in(name):
    return [words for check, words in CHECKS if not check(name)]


# the report: the only action
def print_report(names):
    for name in names:
        if problems := problems_in(name):
            print(name, "->", ", ".join(problems))
