"""Building elements and loading model files."""

import json

import pytest

from ifc_auditor import Element, InvalidElement, ModelError, load_model


def test_sample_model_has_nine_raw_elements(raw_model):
    assert len(raw_model) == 9


def test_from_dict_tidies_the_storey():
    element = Element.from_dict(
        {"id": "W1", "type": "IfcWall", "storey": " l01"}
    )
    assert element.storey == "L01"


@pytest.mark.parametrize(
    ("raw", "problems"),
    [
        ("W9", ["not a dictionary"]),
        ({"type": "IfcWall"}, ["missing id"]),
        ({"id": "W1"}, ["missing type"]),
        (
            {"id": "W1", "type": "IfcWall", "pset": []},
            ["pset is not a dictionary"],
        ),
        (
            {"id": "W1", "type": "IfcWall", "storey": 3},
            ["storey is not text"],
        ),
    ],
)
def test_from_dict_problems(raw, problems):
    with pytest.raises(InvalidElement) as info:
        Element.from_dict(raw, 0)
    assert info.value.problems == problems


@pytest.mark.parametrize(
    ("text", "message"),
    [
        ("{", "not valid JSON"),
        ("[]", "not an ifc-auditor/1 model"),
        (
            '{"schema": "ifc-auditor/1", "elements": {}}',
            "must be a list",
        ),
    ],
)
def test_load_model_errors(tmp_path, text, message):
    path = tmp_path / "model.json"
    path.write_text(text, encoding="utf-8")
    with pytest.raises(ModelError, match=message):
        load_model(path)


def test_load_model_missing_file(tmp_path):
    with pytest.raises(ModelError, match="file not found"):
        load_model(tmp_path / "none.json")


def test_load_model_round_trip(tmp_path):
    doc = {
        "schema": "ifc-auditor/1",
        "elements": [{"id": "Kapı-1", "type": "IfcDoor"}],
    }
    path = tmp_path / "m.json"
    path.write_text(
        json.dumps(doc, ensure_ascii=False), encoding="utf-8"
    )
    assert load_model(path) == doc["elements"]
