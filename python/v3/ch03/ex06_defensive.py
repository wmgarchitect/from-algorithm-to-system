"""Three ways to call code that does not follow our discipline."""

import copy

from legacy_round import legacy_reset, legacy_round


def make_windows():
    return [{"id": "W-01", "width": 1210}, {"id": "W-02", "width": 930}]


def widths(windows):
    return [w["width"] for w in windows]


def round_safe(windows):
    outgoing = copy.deepcopy(windows)  # rule 1: copy what goes out
    result = legacy_round(outgoing)
    return copy.deepcopy(result)  # rule 2: copy what comes in


windows = make_windows()  # 1: direct call
rounded = legacy_round(windows)
legacy_reset()
print("direct:  ", widths(windows), widths(rounded))

windows = make_windows()  # 2: copy on the way out only
rounded = legacy_round(copy.deepcopy(windows))
legacy_reset()
print("out only:", widths(windows), widths(rounded))

windows = make_windows()  # 3: both rules
rounded = round_safe(windows)
legacy_reset()
print("both:    ", widths(windows), widths(rounded))
