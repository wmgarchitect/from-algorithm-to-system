"""Chapter 3.11 task: a small schema checker for configuration data.

A schema is itself data, a dict such as
    {"type": "dict",
     "keys": {"name": {"type": "str"},
              "limit": {"type": "number", "min": 0, "default": 850}},
     "required": ["name"]}

Types: "str", "int", "number" (int or float), "bool", "list"
(with "items": schema), "dict" (with "keys": {name: schema} and
"required": [names]). Optional checks: "enum": [values] for any
type, "min" and "max" for int and number. True and False are bool
only: never int or number.
"""

from typing import Any


def validate(
    data: Any, schema: dict, path: str = "config"
) -> list[str]:
    """Every problem, as "<path>: <message>", in this order: for a
    dict, its missing required keys (sorted), then its unknown keys
    (sorted), then the problems inside each present key (keys
    sorted); for a list, the problems of each item in order. Paths
    look like config.rules[2].value. Messages:
      "expected <type>, got <python type name>"
      "missing required key '<k>'"      (path of the dict)
      "unknown key '<k>'"               (path of the dict)
      "<value!r> not one of <enum list>"
      "<value> below minimum <min>"  /  "<value> above maximum <max>"
    A value of the wrong type gets only the type message."""
    raise NotImplementedError("Chapter 3.11 task")


def with_defaults(data: Any, schema: dict) -> Any:
    """A copy of valid data with every missing key that has a
    "default" in its schema filled in, at any depth (inside dicts
    and list items). The input is not changed."""
    raise NotImplementedError("Chapter 3.11 task")


def load(text: str, schema: dict) -> Any:
    """Parse JSON text, validate it, and return it with defaults.
    ValueError whose message has one line per problem if it is
    invalid (or one line if the JSON itself cannot be parsed)."""
    raise NotImplementedError("Chapter 3.11 task")
