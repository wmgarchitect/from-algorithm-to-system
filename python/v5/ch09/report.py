"""Elements by cost section, with everything that could not be
placed and why."""

from collections import Counter

from classify import code_of, lookup


def by_section(model, system, sections, known):
    """(Counter of sections, [(element name, reason)])."""
    count, problems = Counter(), []
    for e in model.by_type("IfcElement"):
        code = code_of(e, system)
        if code is None:
            problems.append((e.Name, "no code"))
        elif code not in known:
            problems.append((e.Name, f"unknown code {code}"))
        elif lookup(sections, code) is None:
            problems.append((e.Name, f"no section for {code}"))
        else:
            count[lookup(sections, code)] += 1
    return count, sorted(problems)
