"""Compare two versions of a nested model, skipping shared parts."""


def changes(old, new, path=(), seen=None):
    """Paths whose values differ between two versions. A branch
    that is the same object in both is skipped without a look."""
    if seen is not None:
        seen.append(path)
    if old is new:
        return []
    if isinstance(old, dict) and isinstance(new, dict):
        found = []
        for key in old.keys() | new.keys():
            if key not in old or key not in new:
                found.append(path + (key,))
            else:
                found += changes(
                    old[key], new[key], path + (key,), seen
                )
        return sorted(found)
    return [path] if old != new else []


def size(tree):
    if isinstance(tree, dict):
        return 1 + sum(size(v) for v in tree.values())
    return 1
