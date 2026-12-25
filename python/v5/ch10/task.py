"""Chapter 5.10 task: an honest summary of an IDS check.

Every function takes ifctester objects after doc.validate(model)
has run. Do not import this chapter's delivery.py or mini.py.
A specification is "prohibited" when its maxOccurs is 0: then every
element it applies to is a failure.
"""


def outcome(spec, element) -> str:
    """One of "pass", "fail" and "n/a", for one element and one
    validated specification."""
    raise NotImplementedError("Chapter 5.10 task")


def rates(doc) -> dict:
    """{specification name: passed / applicable}. None when the
    specification applies to nothing. For a prohibited one: 0.0
    when it applies to anything, 1.0 when it applies to nothing."""
    raise NotImplementedError("Chapter 5.10 task")


def untested(doc) -> list[str]:
    """Names of the specifications that are not prohibited and
    applied to no element, in the order of the document."""
    raise NotImplementedError("Chapter 5.10 task")


def verdict(doc) -> str:
    """Returns "fail" when any element fails any specification;
    "incomplete" when nothing fails and some specification is
    untested; otherwise "pass"."""
    raise NotImplementedError("Chapter 5.10 task")
