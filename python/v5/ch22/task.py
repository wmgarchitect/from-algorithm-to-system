"""Chapter 5.22 task: the numbers of a report, in plain Python.

`results` is a list of rules.Result(rule, guid, name, status), as
rules.run returns it. You may import rules.py and deliveries.py.
Do not import store.py or report.py, and do not use sqlite3.
"""


def tally(results, rules) -> dict:
    """{rule: (passed, failed, unknown)} for every rule id in
    `rules`, in that order, with (0, 0, 0) for a rule that judged
    nothing."""
    raise NotImplementedError("Chapter 5.22 task")


def proven(results, rules) -> dict:
    """{rule: passed / judged} for every rule id in `rules`, and
    None, not a number, for a rule that judged nothing. An unknown
    result is judged and not passed."""
    raise NotImplementedError("Chapter 5.22 task")


def clean_share(results):
    """The share of things with no fault: of the distinct guids in
    the results, the fraction whose every result is a pass. None
    when there are no results."""
    raise NotImplementedError("Chapter 5.22 task")


def movement(before, after, present) -> dict:
    """What became of the failures between two deliveries, as
    {"fixed": [...], "new": [...], "open": [...], "removed": [...]}
    with sorted lists of (rule, guid). A failure of `before` is
    open if it fails in `after`; removed if its guid is not in
    `present`, the set of guids that exist in the later delivery;
    otherwise fixed. A failure of `after` that was not a failure
    of `before` is new."""
    raise NotImplementedError("Chapter 5.22 task")


def shares(counts, total=100) -> list[int]:
    """Whole numbers in proportion to `counts` that add up to
    exactly `total` (largest remainder method): round each exact
    share down, then give the units left over one each to the
    largest fractional parts, the earlier position first on a tie.
    All zeros when the counts add up to zero."""
    raise NotImplementedError("Chapter 5.22 task")
