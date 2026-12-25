"""Chapter 5.3 task: a class filter that asks the schema.

A rule file names IFC classes: "check every IfcWall". These three
functions turn such names into exact answers for one schema, and
say whether a rule file will work on another version.
"""


def concrete(schema, name) -> list[str]:
    """Every entity an instance could have when it "is a" name: the
    entity itself and all its subtypes, at any depth, leaving out
    the abstract ones. Sorted. The name is matched whatever its
    case. Raise ValueError for a name the schema does not have."""
    raise NotImplementedError("Chapter 5.3 task")


def common_ancestor(schema, a, b) -> str | None:
    """The nearest entity both a and b are kinds of. An entity is
    a kind of itself. None when they share no ancestor."""
    raise NotImplementedError("Chapter 5.3 task")


def portable(names, schemas) -> dict:
    """Which of the names exist in every one of the schemas.

    Return {"everywhere": [names found in all schemas, in the order
    given], "missing": {name: [schema.name() of each schema that
    lacks it, in the order given]}}."""
    raise NotImplementedError("Chapter 5.3 task")
