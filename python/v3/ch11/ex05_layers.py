"""Settings in layers: office, then project, then this run."""

OFFICE = {
    "units": "mm",
    "door": {"min_width": 850, "max_force_n": 30},
    "corridor": {"min_width": 1200},
    "report": {"format": "pdf", "language": "en"},
}
PROJECT = {"door": {"min_width": 900}, "report": {"language": "tr"}}
RUN = {"report": {"format": "csv"}}


def flatten(d, prefix=""):
    for key, value in d.items():
        if isinstance(value, dict):
            yield from flatten(value, prefix + key + ".")
        else:
            yield prefix + key, value


def layered(*layers):
    """Later layers win, key by key. Returns values and their source."""
    values, origin = {}, {}
    for name, layer in layers:
        for path, value in flatten(layer):
            values[path] = value
            origin[path] = name
    return values, origin


values, origin = layered(
    ("office", OFFICE), ("project", PROJECT), ("run", RUN)
)
for path in sorted(values):
    print(f"{path:<18} {values[path]!s:<5} from {origin[path]}")
print(OFFICE["door"]["min_width"], len(values))
