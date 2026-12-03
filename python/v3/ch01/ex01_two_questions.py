"""Ask each function the same question twice."""


def deviation(required, actual):
    """Percentage by which an area misses its requirement."""
    return (actual - required) / required * 100


issued = []


def issue_sheet(name):
    """Record a sheet as issued and return its issue number."""
    issued.append(name)
    return len(issued)


print(deviation(20.0, 21.0), deviation(20.0, 21.0))
print(issue_sheet("A-101"), issue_sheet("A-101"))
print(issued)
