"""Acceptance tests for the chapter 1.13 task. Do not change them."""

import json

import pytest

from task import main

HEADER = "element_id,rule,message\n"
OLD = HEADER + (
    "D1,door_width,Width 850 below 900\n"
    "W2,fire_rating,missing FireRating\n"
)
NEW = HEADER + (
    "D1,door_width,Width 850 below 900\n"
    "D4,door_width,Width is not a number: '850'\n"
    "#7,invalid_element,missing id\n"
)


@pytest.fixture
def reports(tmp_path):
    old = tmp_path / "old.csv"
    new = tmp_path / "new.csv"
    old.write_text(OLD, encoding="utf-8")
    new.write_text(NEW, encoding="utf-8")
    return str(old), str(new)


def test_new_and_fixed_issues_are_listed(capsys, reports):
    assert main(list(reports)) == 1
    assert capsys.readouterr().out == (
        "+ #7 invalid_element: missing id\n"
        "+ D4 door_width: Width is not a number: '850'\n"
        "- W2 fire_rating: missing FireRating\n"
        "2 new, 1 fixed\n"
    )


def test_only_fixed_issues_exit_0(capsys, reports):
    old, new = reports
    assert main([new, old]) == 1
    capsys.readouterr()
    fixed_only = HEADER + "D1,door_width,Width 850 below 900\n"
    with open(new, "w", encoding="utf-8") as f:
        f.write(fixed_only)
    assert main([old, new]) == 0
    assert capsys.readouterr().out == (
        "- W2 fire_rating: missing FireRating\n0 new, 1 fixed\n"
    )


def test_only_new(capsys, reports):
    main([*reports, "--only", "new"])
    out = capsys.readouterr().out
    assert "- W2" not in out
    assert out.endswith("2 new, 1 fixed\n")


def test_json_format(capsys, reports):
    main([*reports, "--format", "json"])
    data = json.loads(capsys.readouterr().out)
    assert data == {
        "new": [["#7", "invalid_element", "missing id"],
                ["D4", "door_width", "Width is not a number: '850'"]],
        "fixed": [["W2", "fire_rating", "missing FireRating"]],
    }


def test_identical_reports(capsys, reports):
    old, _ = reports
    assert main([old, old]) == 0
    assert capsys.readouterr().out == "0 new, 0 fixed\n"


def test_missing_file_exits_3(capsys, reports, tmp_path):
    old, _ = reports
    assert main([old, str(tmp_path / "none.csv")]) == 3
    captured = capsys.readouterr()
    assert captured.out == ""
    assert captured.err.startswith("error: ")
    assert "none.csv" in captured.err


@pytest.mark.parametrize("argv", [[], ["one.csv"], ["a", "b", "--only",
                                                     "all"]])
def test_wrong_usage_exits_2(argv):
    with pytest.raises(SystemExit) as info:
        main(argv)
    assert info.value.code == 2


def test_help_describes_the_arguments(capsys):
    with pytest.raises(SystemExit) as info:
        main(["--help"])
    assert info.value.code == 0
    out = capsys.readouterr().out
    assert "OLD" in out and "NEW" in out and "--format" in out
