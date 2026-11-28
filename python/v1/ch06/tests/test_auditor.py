import subprocess
import sys

import pytest

import ifc_auditor
from ifc_auditor import audit, load_model

MODULES = ["errors", "rules", "model", "audit", "report", "__main__"]


def run(*args):
    return subprocess.run([sys.executable, *args], capture_output=True,
                          text=True)


def test_public_api():
    assert sorted(ifc_auditor.__all__) == sorted([
        "audit", "load_model", "format_report", "write_report_csv",
        "RULES", "AuditError", "InvalidElement", "ModelError"])
    assert ifc_auditor.__version__ == "0.6.0"


def test_sample_model_audit():
    issues = audit(load_model("models/small_office.json"))
    assert len(issues) == 5
    assert issues[0] == ("#7", "invalid_element", "missing id")


@pytest.mark.parametrize("name", MODULES)
def test_each_module_imports_on_its_own_without_output(name):
    result = run("-c", f"import ifc_auditor.{name}")
    assert result.returncode == 0, result.stderr
    assert result.stdout == ""


def test_command_line_exit_codes(tmp_path):
    report = tmp_path / "r.csv"
    ok = run("-m", "ifc_auditor", "models/small_office.json",
             str(report))
    assert ok.returncode == 0 and report.exists()
    assert run("-m", "ifc_auditor").returncode == 2
    missing = run("-m", "ifc_auditor", "models/nope.json")
    assert missing.returncode == 1
    assert missing.stdout.startswith("error: ")
