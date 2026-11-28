"""Reports, the audit as a whole, and the command line."""

import csv

from ifc_auditor import Issue, audit, format_report, write_report_csv
from ifc_auditor.__main__ import main


def test_audit_of_sample_model(raw_model):
    issues = audit(raw_model)
    assert len(issues) == 6
    assert issues == sorted(issues)


def test_format_report_empty_and_full():
    assert format_report([]) == "No issues found."
    text = format_report([Issue("W1", "storey", "no storey")])
    assert text.splitlines() == [
        "1 issue(s)",
        "  storey: 1",
        "- W1: no storey",
    ]


def test_csv_report(tmp_path, raw_model):
    path = write_report_csv(audit(raw_model), tmp_path / "r.csv")
    with open(path, newline="", encoding="utf-8") as f:
        rows = list(csv.reader(f))
    assert rows[0] == ["element_id", "rule", "message"]
    assert len(rows) == 7


def test_cli_success(capsys, model_path):
    assert main([str(model_path)]) == 0
    out = capsys.readouterr().out
    assert out.startswith("ifc-auditor 0.12.0\n6 issue(s)")


def test_cli_usage_and_errors(capsys, tmp_path):
    assert main([]) == 2
    assert main([str(tmp_path / "none.json")]) == 1
    assert "error:" in capsys.readouterr().out


def test_cli_version(capsys):
    assert main(["--version"]) == 0
    assert capsys.readouterr().out == "ifc-auditor 0.12.0\n"
