"""A first look at a file that arrived, with no library at all."""

from collections import Counter

from step import dangling, read, referenced_by


def audit(text) -> dict:
    header, instances = read(text)
    back = referenced_by(instances)
    guids = Counter(
        i.args[0]
        for i in instances.values()
        if i.args
        and isinstance(i.args[0], str)
        and len(i.args[0]) == 22
    )
    loose = [
        i
        for i in back
        if not back[i]
        and not instances[i].entity.startswith("IFCREL")
        and instances[i].entity != "IFCPROJECT"
    ]
    return {
        "schema": header["FILE_SCHEMA"][0][0],
        "application": header["FILE_NAME"][5],
        "instances": len(instances),
        "entities": Counter(i.entity for i in instances.values()),
        "dangling": dangling(instances),
        "repeated_guids": sorted(g for g, n in guids.items() if n > 1),
        "loose": loose,
    }
