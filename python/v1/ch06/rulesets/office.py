"""An office's own rules, mixed with things that are not rules."""
from rulesets.shared import check_shared  # noqa: F401

check_limit = 900
CHECK_MODE = "strict"


def check_window_sill(element):
    return None


def check_area(element):
    return None


def _check_draft(element):
    return None


def helper(element):
    return None


class check_class:
    pass
