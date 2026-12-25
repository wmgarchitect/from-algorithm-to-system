"""Chapter 5.5 task: four questions answered by walking relationships.

Elements belong to a storey in more than one way: contained in it,
part of something contained in it, or part of a part. Openings are
elements to the schema and are left out of every answer here.
"""


def contents(model, spatial_name) -> list[str]:
    """Sorted names of every element inside the spatial element of
    that name, by any route: contained in it, contained in a spatial
    element below it (a building has its storeys' contents), or a
    part, at any depth, of something that is. Openings are left
    out. Raise ValueError when no spatial element has the name."""
    raise NotImplementedError("Chapter 5.5 task")


def hosted(model, element_name) -> list[str]:
    """Sorted names of the elements that fill openings in the
    element of that name. Raise ValueError for an unknown name."""
    raise NotImplementedError("Chapter 5.5 task")


def unplaced(model) -> list[str]:
    """Sorted names of the elements, openings left out, from which
    no chain of containment, aggregation or hosting leads up to the
    project."""
    raise NotImplementedError("Chapter 5.5 task")


def mismatched(model) -> list[tuple]:
    """(element, its storey, host, the host's storey) for every
    element that fills an opening in a host on a different storey,
    as names, sorted."""
    raise NotImplementedError("Chapter 5.5 task")
