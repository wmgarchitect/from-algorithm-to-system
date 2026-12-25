"""A delivery report that says what was checked, what failed, and
what was never tested."""


def verdicts(doc) -> list[tuple]:
    """(specification, verdict, detail) after doc.validate(model)."""
    out = []
    for spec in doc.specifications:
        found = sorted(e.Name for e in spec.applicable_entities)
        failed = sorted(e.Name for e in spec.failed_entities)
        if spec.maxOccurs == 0:
            if found:
                out.append(
                    (spec.name, "FAIL", "found " + ", ".join(found))
                )
            else:
                out.append((spec.name, "pass", "none found"))
        elif not found:
            out.append((spec.name, "NOT TESTED", "applies to nothing"))
        elif failed:
            detail = f"{len(failed)} of {len(found)}: " + ", ".join(
                failed
            )
            out.append((spec.name, "FAIL", detail))
        else:
            out.append((spec.name, "pass", f"all {len(found)}"))
    return out
