"""Rule settings read from a TOML file."""

import tomllib
from collections.abc import Callable, Mapping
from pathlib import Path

from .errors import AuditError
from .rules import (
    DoorWidthRule,
    FireRatingRule,
    KnownStoreyRule,
    Rule,
    StoreyRule,
)

type Options = dict[str, object]


class SettingsError(AuditError):
    """A settings file that cannot be read or does not make sense."""


def load_settings(path: str | Path) -> dict[str, object]:
    """Return the contents of a TOML settings file, or raise."""
    path = Path(path)
    try:
        with open(path, "rb") as f:
            return tomllib.load(f)
    except FileNotFoundError as err:
        raise SettingsError(f"{path}: file not found") from err
    except tomllib.TOMLDecodeError as err:
        raise SettingsError(f"{path}: {err}") from err


def _text_list(options: Options, key: str) -> list[str]:
    value = options.pop(key)
    if not isinstance(value, list) or not all(
        isinstance(item, str) for item in value
    ):
        raise ValueError(f"{key} must be a list of text")
    return value


def _no_more(options: Options) -> None:
    if options:
        raise ValueError(f"unknown option {', '.join(sorted(options))}")


def _fire_rating(options: Options) -> Rule:
    types = FireRatingRule().types
    if "types" in options:
        types = frozenset(_text_list(options, "types"))
    _no_more(options)
    return FireRatingRule(types)


def _door_width(options: Options) -> Rule:
    width = options.pop("min_width", 900)
    if not isinstance(width, int) or isinstance(width, bool):
        raise ValueError("min_width must be a whole number of mm")
    _no_more(options)
    return DoorWidthRule(width)


def _storey(options: Options) -> Rule:
    _no_more(options)
    return StoreyRule()


def _known_storey(options: Options) -> Rule:
    if "storeys" not in options:
        raise ValueError("storeys is required")
    storeys = frozenset(_text_list(options, "storeys"))
    _no_more(options)
    return KnownStoreyRule(storeys)


BUILDERS: dict[str, Callable[[Options], Rule]] = {
    "fire_rating": _fire_rating,
    "door_width": _door_width,
    "storey": _storey,
    "known_storey": _known_storey,
}


def rules_from_settings(doc: Mapping[str, object]) -> list[Rule]:
    """Build the rules named in the [rules] table, or raise."""
    section = doc.get("rules")
    if not isinstance(section, dict):
        raise SettingsError("settings need a [rules] table")
    rules: list[Rule] = []
    problems: list[str] = []
    for name, value in section.items():
        if name not in BUILDERS:
            problems.append(f"unknown rule {name!r}")
            continue
        if not isinstance(value, dict):
            problems.append(f"rules.{name} must be a table")
            continue
        options: Options = dict(value)
        if options.pop("enabled", True) is False:
            continue
        try:
            rules.append(BUILDERS[name](options))
        except ValueError as err:
            problems.append(f"rules.{name}: {err}")
    if problems:
        raise SettingsError("; ".join(problems))
    return rules
