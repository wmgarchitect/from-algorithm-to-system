"""Read the text of an IFC file by hand: the STEP physical file
format (ISO 10303-21), with no library.

A file is a list of statements that end in a semicolon. A statement
in the DATA section is one instance: #id=ENTITY(arguments). This
module turns the text into Instance records and the references
between them, and knows nothing about what the entities mean.
"""

from dataclasses import dataclass


@dataclass(frozen=True)
class Ref:
    """A reference to another instance: #31 in the file."""

    id: int


@dataclass(frozen=True)
class Enum:
    """An enumeration value: .ELEMENT. in the file."""

    name: str


@dataclass(frozen=True)
class Typed:
    """A value that states its type: IFCLABEL('EI 30') in the file."""

    type: str
    value: object


DERIVED = Enum("*")  # the file's *, a value the schema computes


@dataclass
class Instance:
    id: int
    entity: str
    args: list


def statements(text):
    """Yield each statement without its semicolon. Comments are
    dropped; semicolons and comment marks inside strings are text."""
    out, in_string, i = [], False, 0
    while i < len(text):
        c = text[i]
        if not in_string and text.startswith("/*", i):
            i = text.index("*/", i) + 2
            continue
        if c == "'":
            in_string = not in_string
        if c == ";" and not in_string:
            yield "".join(out).strip()
            out = []
        else:
            out.append(c)
        i += 1


def split_args(text) -> list[str]:
    """Split on the commas that are not inside a string or inside
    parentheses."""
    parts, start, depth, in_string = [], 0, 0, False
    for i, c in enumerate(text):
        if c == "'":
            in_string = not in_string
        elif in_string:
            continue
        elif c == "(":
            depth += 1
        elif c == ")":
            depth -= 1
        elif c == "," and depth == 0:
            parts.append(text[start:i].strip())
            start = i + 1
    last = text[start:].strip()
    return parts + [last] if last or parts else []


def parse_value(token):
    """One argument as a Python value."""
    if token == "$":
        return None
    if token == "*":
        return DERIVED
    if token.startswith("#"):
        return Ref(int(token[1:]))
    if token.startswith("'"):
        return token[1:-1].replace("''", "'")
    if token.startswith("("):
        return [parse_value(t) for t in split_args(token[1:-1])]
    if token.startswith("."):
        name = token[1:-1]
        return {"T": True, "F": False}.get(name, Enum(name))
    if token[0].isalpha():
        name, _, inner = token.partition("(")
        return Typed(name, parse_value(inner[:-1]))
    return (
        float(token) if any(c in token for c in ".Ee") else int(token)
    )


def parse_line(statement) -> Instance:
    """'#31=IFCDOOR(...)' as an Instance."""
    left, _, right = statement.partition("=")
    entity, _, inside = right.strip().partition("(")
    return Instance(
        int(left.strip()[1:]),
        entity.strip(),
        [parse_value(t) for t in split_args(inside.strip()[:-1])],
    )


def read(text) -> tuple[dict, dict[int, Instance]]:
    """(header, instances by id). Raise ValueError for a repeated
    id."""
    header, instances, section = {}, {}, None
    for s in statements(text):
        s = s.replace("\n", "")
        if s in ("HEADER", "DATA"):
            section = s
        elif s == "ENDSEC":
            section = None
        elif section == "HEADER":
            name, _, inside = s.partition("(")
            header[name] = [
                parse_value(t) for t in split_args(inside[:-1])
            ]
        elif section == "DATA":
            inst = parse_line(s)
            if inst.id in instances:
                raise ValueError(f"#{inst.id} is defined twice")
            instances[inst.id] = inst
    return header, instances


def refs(value):
    """Every instance id a value refers to, at any depth."""
    if isinstance(value, Ref):
        yield value.id
    elif isinstance(value, Typed):
        yield from refs(value.value)
    elif isinstance(value, list):
        for v in value:
            yield from refs(v)


def dangling(instances) -> list[tuple[int, int]]:
    """(id, missing id) for every reference to nothing."""
    return sorted(
        (i.id, r)
        for i in instances.values()
        for r in refs(i.args)
        if r not in instances
    )


def referenced_by(instances) -> dict[int, list[int]]:
    """{id: ids of the instances that refer to it}."""
    back = {i: [] for i in instances}
    for inst in instances.values():
        for r in refs(inst.args):
            if r in back:
                back[r].append(inst.id)
    return back
