"""A report as one HTML file: a table, a chart, no scripts."""

from html import escape

PASS, FAIL, UNKNOWN = "#1f4e79", "#b23a2e", "#c4c4c4"
CSS = """body{font:14px/1.45 sans-serif;margin:2em;color:#1a1a1a}
table{border-collapse:collapse}td,th{padding:3px 10px;
border-bottom:1px solid #ddd;text-align:left}
td.n{text-align:right}.fail{color:#b23a2e;font-weight:600}"""


def chart(rows, width=640, bar=300):
    """Stacked bars, one for each rule: (id, title, judged, passed,
    failed, unknown). Every bar starts at zero and shows its
    counts; a rule that judged nothing gets an empty frame."""
    out = []
    for i, (rule, title, judged, passed, failed, unknown) in enumerate(
        rows
    ):
        y = 8 + 26 * i
        out.append(
            f'<text x="0" y="{y + 13}">{escape(rule)} '
            f"{escape(title)}</text>"
        )
        x = 250
        parts = ((passed, PASS), (failed, FAIL), (unknown, UNKNOWN))
        for count, colour in parts:
            w = bar * count / judged if judged else 0
            out.append(
                f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" '
                f'height="16" fill="{colour}"/>'
            )
            x += w
        out.append(
            f'<rect x="250" y="{y}" width="{bar}" height="16" '
            'fill="none" stroke="#1a1a1a" stroke-width="0.6"/>'
        )
        note = (
            f"{passed} pass, {failed} fail, {unknown} unknown"
            if judged
            else "nothing to judge"
        )
        out.append(
            f'<text x="{258 + bar}" y="{y + 13}" '
            f'fill="#555">{note}</text>'
        )
    height = 16 + 26 * len(rows)
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" '
        f'height="{height}" viewBox="0 0 {width + 110} {height}" '
        'font-family="sans-serif" font-size="11">'
        + "".join(out)
        + "</svg>"
    )


def table(headers, rows, marked=()):
    """An HTML table. Every cell is escaped; numbers go right; a
    cell whose text is in `marked` is given the class fail."""
    head = "".join(f"<th>{escape(h)}</th>" for h in headers)
    body = []
    for row in rows:
        cells = []
        for value in row:
            kind = "n" if isinstance(value, (int, float)) else ""
            if str(value) in marked:
                kind = "fail"
            cells.append(
                f'<td class="{kind}">{escape(str(value))}</td>'
            )
        body.append("<tr>" + "".join(cells) + "</tr>")
    return f"<table><tr>{head}</tr>" + "".join(body) + "</table>"


def page(title, stamp, by_rule, failures):
    """The whole report as one self-contained HTML document."""
    return "\n".join(
        [
            "<!doctype html>",
            '<html lang="en"><meta charset="utf-8">',
            f"<title>{escape(title)}</title><style>{CSS}</style>",
            f"<h1>{escape(title)}</h1><p>{escape(stamp)}</p>",
            "<h2>By rule</h2>",
            chart(by_rule),
            "<h2>What to fix</h2>",
            table(["Rule", "Element", "Status"], failures, {"fail"}),
            "</html>",
        ]
    )
