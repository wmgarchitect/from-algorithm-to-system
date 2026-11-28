"""The auditor reports what it does through logging."""

import logging

from ifc_auditor import audit
from ifc_auditor.__main__ import main


class BrokenRule:
    id = "broken"

    def check(self, element: object) -> str | None:
        raise KeyError("Width")


def test_audit_logs_a_summary_at_info(caplog, raw_model):
    with caplog.at_level(logging.INFO, logger="ifc_auditor"):
        audit(raw_model)
    assert "checked 8 elements with 3 rules: 6 issues" in caplog.text


def test_invalid_elements_are_warned_about(caplog, raw_model):
    with caplog.at_level(logging.WARNING, logger="ifc_auditor"):
        audit(raw_model)
    warnings = [r for r in caplog.records if r.levelname == "WARNING"]
    assert [r.getMessage() for r in warnings] == [
        "skipping #7: missing id"
    ]


def test_rule_failure_traceback_only_at_debug(caplog):
    raw = [{"id": "W1", "type": "IfcWall"}]
    with caplog.at_level(logging.WARNING, logger="ifc_auditor"):
        audit(raw, [BrokenRule()])
    assert not caplog.records[-1].exc_info
    caplog.clear()
    with caplog.at_level(logging.DEBUG, logger="ifc_auditor"):
        audit(raw, [BrokenRule()])
    failed = [r for r in caplog.records if "failed" in r.getMessage()]
    assert failed[0].exc_info


def test_library_code_does_not_print(capsys, raw_model):
    audit(raw_model)
    captured = capsys.readouterr()
    assert captured.out == "" and captured.err == ""


def test_verbose_flags_change_the_level(capsys, model_path):
    assert main(["-vv", str(model_path)]) == 0
    assert logging.getLogger().level == logging.DEBUG
    assert main([str(model_path)]) == 0
    assert logging.getLogger().level == logging.WARNING
