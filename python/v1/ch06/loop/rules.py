from loop.report import format_issue

LIMIT = 900


def check(width):
    return None if width >= LIMIT else format_issue(width)
