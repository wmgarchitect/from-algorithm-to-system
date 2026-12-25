"""Chapter 5.11 task: two rules and an honest verdict.

A result is a tuple (rule, door name, outcome, note) with outcome
one of "pass", "fail", "n/a" and "unknown". "unknown" means the
model does not hold what the rule needs to decide: it is never a
pass. Do not import this chapter's rules.py.

The fire resistance of a label is its last whole number, in
minutes: "EI 30" is 30, "REI 60" is 60, "fire" has none.
"""


def stair_doors(model, least=30) -> list[tuple]:
    """Rule S1, one result for every door: a door that bounds a
    space of the zone "Escape" has a fire rating of at least
    `least` minutes and closes itself.
    n/a: the door bounds no such space. unknown: its FireRating or
    its SelfClosing is not stated, or the rating has no number.
    fail: the rating is too low or SelfClosing is false."""
    raise NotImplementedError("Chapter 5.11 task")


def exit_widths(model, least=0.85, frame=0.1) -> list[tuple]:
    """Rule S2, one result for every door: a fire exit has a clear
    width, its overall width in metres less `frame`, of at least
    `least`. n/a: the door is not a fire exit. unknown: it has no
    overall width."""
    raise NotImplementedError("Chapter 5.11 task")


def summary(results) -> dict:
    """{rule: {"pass": n, "fail": n, "n/a": n, "unknown": n}}."""
    raise NotImplementedError("Chapter 5.11 task")


def status(results) -> str:
    """Returns "fail" when any result fails; "undetermined" when none
    fails and any is unknown; otherwise "pass"."""
    raise NotImplementedError("Chapter 5.11 task")
