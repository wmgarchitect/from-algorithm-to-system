"""Acceptance tests for the chapter 1.6 task. Do not change them."""
import sys

import pytest

import rulesets.office
from task import find_rules


def names(rules):
    return [rule.__name__ for rule in rules]


def test_rules_defined_in_the_module_sorted_by_name():
    assert names(find_rules(rulesets.office)) == [
        "check_area", "check_window_sill"]


def test_results_are_the_functions_themselves():
    rules = find_rules(rulesets.office)
    assert rules[0] is rulesets.office.check_area


def test_imported_functions_are_not_this_modules_rules():
    assert "check_shared" not in names(find_rules(rulesets.office))


def test_values_classes_and_private_names_are_skipped():
    found = names(find_rules(rulesets.office))
    for name in ["check_limit", "check_class", "_check_draft",
                 "helper", "CHECK_MODE"]:
        assert name not in found


def test_dotted_name_is_imported_first():
    sys.modules.pop("rulesets.empty", None)
    assert find_rules("rulesets.empty") == []
    assert names(find_rules("rulesets.office")) == [
        "check_area", "check_window_sill"]


def test_unknown_module_name_raises_module_not_found():
    with pytest.raises(ModuleNotFoundError):
        find_rules("rulesets.does_not_exist")


def test_the_auditors_own_rules_are_found():
    found = names(find_rules("ifc_auditor.rules"))
    assert found == ["check_door_width", "check_fire_rating",
                     "check_storey"]
