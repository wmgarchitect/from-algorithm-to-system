"""Fixtures shared by every test file in this folder."""

import logging
from collections.abc import Callable, Iterator
from pathlib import Path

import pytest

from ifc_auditor import Element, load_model


@pytest.fixture
def model_path() -> Path:
    """The sample model that ships with the chapter."""
    return Path("models/small_office.json")


@pytest.fixture
def raw_model(model_path: Path) -> list[object]:
    """The sample model's raw elements, loaded fresh for each test."""
    return load_model(model_path)


@pytest.fixture
def make_element() -> Callable[..., Element]:
    """A factory for elements: only the fields a test cares about."""

    def make(
        element_type: str = "IfcWall",
        storey: str = "L00",
        element_id: str = "E1",
        **pset: str | int | float | bool | None,
    ) -> Element:
        return Element(element_id, element_type, storey, dict(pset))

    return make


@pytest.fixture(autouse=True)
def reset_logging() -> Iterator[None]:
    """Undo any logging set up by main() after each test."""
    yield
    root = logging.getLogger()
    for handler in root.handlers[:]:
        root.removeHandler(handler)
    root.setLevel(logging.WARNING)
