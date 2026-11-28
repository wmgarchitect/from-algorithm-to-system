"""The command line: commands, options and exit codes."""

import pytest

from ifc_auditor import __version__
from ifc_auditor.__main__ import main


def test_version(capsys):
    with pytest.raises(SystemExit) as info:
        main(["--version"])
    assert info.value.code == 0
    assert capsys.readouterr().out == f"ifc-auditor {__version__}\n"


def test_check_with_issues_exits_1(capsys, model_path):
    assert main(["check", str(model_path)]) == 1
    assert capsys.readouterr().out.startswith("6 issue(s)")


def test_check_clean_model_exits_0(tmp_path, capsys):
    model = tmp_path / "clean.json"
    model.write_text(
        '{"schema": "ifc-auditor/1", "elements": [{"id": "C1",'
        ' "type": "IfcColumn", "storey": "L00"}]}',
        encoding="utf-8",
    )
    assert main(["check", str(model)]) == 0
    assert capsys.readouterr().out == "No issues found.\n"


def test_settings_change_the_rules(capsys, model_path):
    main(["check", str(model_path), "--rules", "models/rules.toml"])
    assert "D1: Width 850" not in capsys.readouterr().out


def test_report_option_writes_csv(tmp_path, model_path):
    report = tmp_path / "r.csv"
    main(["check", str(model_path), "--report", str(report)])
    assert report.read_text(encoding="utf-8").startswith("element_id")


def test_rules_command_lists_rules(capsys):
    assert main(["rules"]) == 0
    assert capsys.readouterr().out.splitlines()[1] == (
        "DoorWidthRule(min_width=900, id='door_width')"
    )


@pytest.mark.parametrize(
    "argv",
    [
        ["check", "models/missing.json"],
        ["rules", "--rules", "models/missing.toml"],
    ],
)
def test_unreadable_input_exits_3(capsys, argv):
    assert main(argv) == 3
    captured = capsys.readouterr()
    assert captured.out == ""
    assert captured.err.startswith("error: ")


@pytest.mark.parametrize("argv", [[], ["audit"], ["check"]])
def test_wrong_usage_exits_2(capsys, argv):
    with pytest.raises(SystemExit) as info:
        main(argv)
    assert info.value.code == 2
    assert "usage:" in capsys.readouterr().err
