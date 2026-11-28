"""Rule settings from TOML."""

import pytest

from ifc_auditor import (
    DoorWidthRule,
    KnownStoreyRule,
    SettingsError,
    load_settings,
    rules_from_settings,
)


def test_sample_settings_build_four_rules():
    rules = rules_from_settings(load_settings("models/rules.toml"))
    assert [rule.id for rule in rules] == [
        "fire_rating",
        "door_width",
        "storey",
        "known_storey",
    ]
    assert rules[1] == DoorWidthRule(850)
    assert rules[3] == KnownStoreyRule(frozenset({"L00", "L01"}))


def test_disabled_rules_are_left_out():
    doc = {"rules": {"storey": {"enabled": False}, "door_width": {}}}
    assert [r.id for r in rules_from_settings(doc)] == ["door_width"]


@pytest.mark.parametrize(
    ("doc", "message"),
    [
        ({}, r"need a \[rules\] table"),
        ({"rules": {"stair": {}}}, "unknown rule 'stair'"),
        (
            {"rules": {"door_width": {"min_width": "900"}}},
            "min_width must be a whole number",
        ),
        (
            {"rules": {"door_width": {"width": 900}}},
            "unknown option width",
        ),
        ({"rules": {"known_storey": {}}}, "storeys is required"),
        (
            {"rules": {"fire_rating": {"types": "IfcWall"}}},
            "types must be a list of text",
        ),
    ],
)
def test_bad_settings_are_explained(doc, message):
    with pytest.raises(SettingsError, match=message):
        rules_from_settings(doc)


def test_all_problems_are_reported_together():
    doc = {"rules": {"stair": {}, "known_storey": {}}}
    with pytest.raises(SettingsError) as info:
        rules_from_settings(doc)
    assert str(info.value) == (
        "unknown rule 'stair'; rules.known_storey: storeys is required"
    )


def test_unreadable_files(tmp_path):
    with pytest.raises(SettingsError, match="file not found"):
        load_settings(tmp_path / "none.toml")
    bad = tmp_path / "bad.toml"
    bad.write_text("[rules\n", encoding="utf-8")
    with pytest.raises(SettingsError, match="bad.toml"):
        load_settings(bad)
