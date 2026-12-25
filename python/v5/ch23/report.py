"""The morning's page: one HTML file, nothing fetched, no script."""

from html import escape

from checks import RULES

CSS = """body{font:14px/1.45 sans-serif;margin:2em}
table{border-collapse:collapse}td,th{padding:3px 10px;
border-bottom:1px solid #ddd;text-align:left}"""


def _table(headers, rows):
    head = "".join(f"<th>{escape(str(h))}</th>" for h in headers)
    body = "".join(
        "<tr>"
        + "".join(f"<td>{escape(str(v))}</td>" for v in row)
        + "</tr>"
        for row in rows
    )
    return f"<table><tr>{head}</tr>{body}</table>"


def page(night, stamp, counts, moves, diff):
    """The report of one night as an HTML document."""
    lines = [
        "<!doctype html>",
        '<html lang="en"><meta charset="utf-8">',
        f"<title>Model health, {escape(night)}</title>",
        f"<style>{CSS}</style>",
        f"<h1>Model health, {escape(night)}</h1>",
        f"<p>Model file {escape(stamp)}.</p>",
    ]
    for kind in ("new", "open", "fixed", "removed"):
        rows = [(rule, RULES[rule], name) for rule, name in moves[kind]]
        lines.append(f"<h2>{kind.capitalize()}: {len(rows)}</h2>")
        if rows:
            lines.append(_table(["Rule", "Says", "Where"], rows))
    lines.append("<h2>By rule</h2>")
    seen = {row[0]: row[1:] for row in counts}
    lines.append(
        _table(
            ["Rule", "Says", "Judged", "Pass", "Fail", "Unknown"],
            [
                (rule, title, *seen.get(rule, (0, 0, 0, 0)))
                for rule, title in RULES.items()
            ],
        )
    )
    if diff is not None:
        lines.append("<h2>Changes in the model</h2>")
        lines.append(
            _table(
                ["", "Count", "Names"],
                [(k, len(v), ", ".join(v)) for k, v in diff.items()],
            )
        )
    return "\n".join(lines + ["</html>"])
