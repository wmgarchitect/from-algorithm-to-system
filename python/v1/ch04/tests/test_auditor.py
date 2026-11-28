import copy

import pytest

from auditor import (MODEL, AuditError, InvalidElement, audit,
                     validate_element)


def test_valid_element_passes_validation():
    validate_element({"id": "W1", "type": "IfcWall"}, 0)


def test_validation_lists_every_problem():
    with pytest.raises(InvalidElement) as info:
        validate_element({"type": 7, "pset": [], "storey": 3}, 5)
    assert info.value.element_id == "#5"
    assert info.value.problems == [
        "missing id", "missing type", "pset is not a dictionary",
        "storey is not text"]


def test_invalid_element_is_an_audit_error():
    assert issubclass(InvalidElement, AuditError)


def test_audit_reports_bad_input_instead_of_crashing():
    issues = audit(MODEL)
    assert ("#4", "invalid_element", "not a dictionary") in issues
    assert ("#3", "invalid_element", "missing id") in issues
    assert ("D2", "invalid_element", "storey is not text") in issues


def test_a_failing_rule_becomes_a_rule_error_issue():
    (issue,) = [i for i in audit(MODEL) if i[1] == "rule_error"]
    assert issue[0] == "D1"
    assert issue[2].startswith("check_door_width failed: TypeError")


def test_strict_mode_raises_the_first_problem():
    with pytest.raises(InvalidElement):
        audit(MODEL, strict=True)
    with pytest.raises(TypeError):
        audit([MODEL[1]], strict=True)


def test_audit_leaves_the_model_untouched():
    before = copy.deepcopy(MODEL)
    audit(MODEL)
    assert MODEL == before


def test_clean_model_gives_no_issues():
    assert audit(MODEL[:1]) == []
