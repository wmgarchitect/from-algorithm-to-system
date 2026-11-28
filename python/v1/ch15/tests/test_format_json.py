"""Acceptance tests for ticket 0001: --format json."""

import json

import pytest

from ifc_auditor import Issue
from ifc_auditor.__main__ import main


def run_json(capsys, *args):
    code = main(["check", *args, "--format", "json"])
    return code, json.loads(capsys.readouterr().out)


def test_json_has_a_count_and_the_issues(capsys, model_path):
    code, doc = run_json(capsys, str(model_path))
    assert doc["count"] == len(doc["issues"]) == 6


def test_each_issue_has_the_report_fields(capsys, model_path):
    _, doc = run_json(capsys, str(model_path))
    for issue in doc["issues"]:
        assert list(issue) == ["element_id", "rule", "message"]


def test_exit_codes_do_not_change_with_the_format(
    capsys, model_path, tmp_path
):
    code, _ = run_json(capsys, str(model_path))
    assert code == 1
    clean = tmp_path / "clean.json"
    clean.write_text(
        '{"schema": "ifc-auditor/1", "elements": []}', encoding="utf-8"
    )
    code, doc = run_json(capsys, str(clean))
    assert (code, doc) == (0, {"count": 0, "issues": []})


def test_stdout_stays_json_with_a_report(capsys, model_path, tmp_path):
    code, doc = run_json(
        capsys, str(model_path), "--report", str(tmp_path / "r.csv")
    )
    assert doc["count"] == 6


def test_text_is_still_the_default(capsys, model_path):
    main(["check", str(model_path)])
    assert capsys.readouterr().out.startswith("6 issue(s)")


def test_unknown_format_is_a_usage_error(model_path):
    with pytest.raises(SystemExit) as info:
        main(["check", str(model_path), "--format", "xml"])
    assert info.value.code == 2


def test_format_json_is_part_of_the_library():
    from ifc_auditor import format_json

    doc = json.loads(format_json([Issue("D3", "storey", "no storey")]))
    assert doc["issues"][0]["element_id"] == "D3"
