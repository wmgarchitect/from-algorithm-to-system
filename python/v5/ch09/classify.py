"""Reading classification codes, and working with them as paths
in a tree."""


def references(element) -> list[tuple]:
    """(system, code, title, "own" or "type") for every code the
    element carries itself or receives from its type."""
    out = []
    holders = [(element, "own")]
    for rel in getattr(element, "IsTypedBy", ()) or ():
        holders.append((rel.RelatingType, "type"))
    for holder, source in holders:
        for rel in holder.HasAssociations:
            if not rel.is_a("IfcRelAssociatesClassification"):
                continue
            ref = rel.RelatingClassification
            if not ref.is_a("IfcClassificationReference"):
                continue
            system = ref.ReferencedSource
            out.append(
                (system.Name, ref.Identification, ref.Name, source)
            )
    return out


def code_of(element, system):
    """The element's code in one system, or None."""
    for name, code, _, _ in references(element):
        if name == system:
            return code
    return None


def path(code, separator="_") -> list[str]:
    """A code and all the codes above it, from the table down:
    EF_25_10 gives EF, EF_25, EF_25_10."""
    parts = code.split(separator)
    return [separator.join(parts[: i + 1]) for i in range(len(parts))]


def lookup(table, code, separator="_"):
    """The value of the longest key of the table that is the code
    itself or one of the codes above it; None when there is none."""
    for candidate in reversed(path(code, separator)):
        if candidate in table:
            return table[candidate]
    return None
