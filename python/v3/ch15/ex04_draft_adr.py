"""Turn a trade-off analysis into the draft of a decision record."""

from textwrap import fill

from matrix import SCORES, WEIGHTS, flips, ranking, totals

SHORT = {
    "deployability": "deploy",
    "testability": "test",
    "availability": "avail",
}


def draft(number, question, weights, scores, date):
    t = totals(weights, scores)
    order = ranking(weights, scores)
    best, second = order[:2]
    agreed = ", ".join(f"{c} {w}" for c, w in weights.items())
    lines = [
        f"# ADR-{number:04}: {question}",
        "",
        f"Date: {date}",
        "Status: Proposed",
        "",
        "## Context",
        fill(f"Weights agreed with the design team: {agreed}.", 68),
        "",
        "| Option | "
        + " | ".join(SHORT.get(c, c) for c in weights)
        + " | Total |",
        "|---" * (len(weights) + 2) + "|",
    ]
    for option in order:
        row = " | ".join(str(scores[option][c]) for c in weights)
        lines.append(f"| {option} | {row} | {t[option]} |")
    changes = ", ".join(
        f"{c} to {new}"
        for c, (new, _) in (
            (c, f) for c, f in flips(weights, scores).items() if f
        )
    )
    lines += [
        "",
        "## Decision",
        f"{best}, ahead of {second}: {t[best]} to {t[second]}.",
        "",
        "## Consequences",
        fill(
            "The margin is small. The winner changes if a single "
            f"weight changes: {changes}. Review this decision "
            "when any of these priorities moves.",
            68,
        ),
    ]
    return lines


for line in draft(
    5, "Where the room checker runs", WEIGHTS, SCORES, "2026-12-10"
):
    print(line)
