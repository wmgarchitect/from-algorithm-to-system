import csv
import json

import pytest

from auditor import AuditError
from model_io import ModelError, load_model, write_report_csv


def write(path, text):
    path.write_text(text, encoding="utf-8")
    return path


def test_load_model_returns_the_elements():
    elements = load_model("models/small_office.json")
    assert len(elements) == 8
    assert elements[0]["id"] == "W1"


def test_missing_file_is_a_model_error_with_cause(tmp_path):
    with pytest.raises(ModelError) as info:
        load_model(tmp_path / "nope.json")
    assert isinstance(info.value.__cause__, FileNotFoundError)
    assert issubclass(ModelError, AuditError)


def test_broken_json_names_the_line(tmp_path):
    path = write(tmp_path / "m.json", '{\n "schema": \n}')
    with pytest.raises(ModelError, match="line 3"):
        load_model(path)


@pytest.mark.parametrize("doc", [
    [], {"elements": []}, {"schema": "other/1", "elements": []}])
def test_wrong_schema_is_refused(tmp_path, doc):
    path = write(tmp_path / "m.json", json.dumps(doc))
    with pytest.raises(ModelError, match="not an ifc-auditor/1"):
        load_model(path)


def test_elements_must_be_a_list(tmp_path):
    doc = {"schema": "ifc-auditor/1", "elements": {"W1": {}}}
    path = write(tmp_path / "m.json", json.dumps(doc))
    with pytest.raises(ModelError, match="must be a list"):
        load_model(path)


def test_report_round_trip(tmp_path):
    issues = [("W1", "check_storey", "no storey"),
              ("Kapı-1", "check_door_width", "Width 850 below 900")]
    path = write_report_csv(issues, tmp_path / "sub" / "r.csv")
    with open(path, newline="", encoding="utf-8") as f:
        rows = list(csv.reader(f))
    assert rows[0] == ["element_id", "rule", "message"]
    assert [tuple(r) for r in rows[1:]] == issues
    assert sorted(p.name for p in path.parent.iterdir()) == ["r.csv"]
