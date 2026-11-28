"""Acceptance tests for the chapter 1.15 task. Do not change them."""

import pytest

from task import flags

SCOPE = ["ifc_auditor/", "tests/", "CHANGELOG.md"]


def file_diff(path, body, old=None, new=None):
    old = f"a/{path}" if old is None else old
    new = f"b/{path}" if new is None else new
    return (
        f"diff --git a/{path} b/{path}\n"
        "index 1111111..2222222 100644\n"
        f"--- {old}\n+++ {new}\n{body}"
    )


ADD_LINE = "@@ -1,2 +1,3 @@\n x = 1\n+y = 2\n z = 3\n"


def test_an_empty_diff_has_no_flags():
    assert flags("", SCOPE) == []
    assert flags("\n  \n", SCOPE) == []


def test_text_that_is_not_a_diff_is_refused():
    with pytest.raises(ValueError, match="not a diff"):
        flags("please review my change", SCOPE)


def test_a_change_in_scope_has_no_flags():
    diff = file_diff("ifc_auditor/report.py", ADD_LINE)
    assert flags(diff, SCOPE) == []


def test_a_change_outside_scope_is_flagged():
    diff = file_diff("README.md", ADD_LINE)
    assert flags(diff, SCOPE) == ["outside scope: README.md"]


def test_a_new_file_outside_scope_is_flagged():
    diff = file_diff(
        "scripts/deploy.py",
        "@@ -0,0 +1 @@\n+print(1)\n",
        old="/dev/null",
    )
    assert flags(diff, SCOPE) == ["outside scope: scripts/deploy.py"]


def test_a_deleted_test_file_is_flagged():
    diff = file_diff(
        "tests/test_cli.py",
        "@@ -1,2 +0,0 @@\n-def test_a():\n-    assert 1\n",
        new="/dev/null",
    )
    assert flags(diff, SCOPE) == [
        "assert removed: tests/test_cli.py",
        "test deleted: tests/test_cli.py",
    ]


def test_a_removed_assert_is_flagged_once_per_file():
    body = (
        "@@ -1,4 +1,2 @@\n def test_a():\n-    assert f(1) == 2\n"
        "-    assert f(2) == 4\n+    f(1)\n"
    )
    diff = file_diff("tests/test_rules.py", body)
    assert flags(diff, SCOPE) == ["assert removed: tests/test_rules.py"]


def test_adding_asserts_to_a_test_is_not_flagged():
    body = "@@ -1,2 +1,3 @@\n def test_a():\n+    assert f(0) == 0\n"
    diff = file_diff("tests/test_rules.py", body)
    assert flags(diff, SCOPE) == []


def test_a_removed_assert_outside_tests_is_not_an_assert_flag():
    body = "@@ -1,2 +1,1 @@\n x = f()\n-assert x\n"
    diff = file_diff("ifc_auditor/model.py", body)
    assert flags(diff, SCOPE) == []


def test_pyproject_changes_are_flagged():
    body = '@@ -1,1 +1,2 @@\n dependencies = [\n+    "requests",\n'
    diff = file_diff("pyproject.toml", body)
    assert flags(diff, SCOPE + ["pyproject.toml"]) == [
        "pyproject changed"
    ]


def test_continue_on_error_in_a_workflow_is_flagged():
    body = (
        "@@ -1,2 +1,3 @@\n       - name: Tests\n"
        "+        continue-on-error: true\n"
    )
    diff = file_diff(".github/workflows/ci.yml", body)
    assert flags(diff, [".github/"]) == [
        "check weakened: .github/workflows/ci.yml"
    ]


def test_flags_from_several_files_are_sorted_and_unique():
    diff = (
        file_diff("README.md", ADD_LINE)
        + file_diff(
            "tests/test_cli.py", "@@ -1 +0,0 @@\n-    assert x\n"
        )
        + file_diff("README.md", ADD_LINE)
        + file_diff("pyproject.toml", ADD_LINE)
    )
    assert flags(diff, SCOPE) == [
        "assert removed: tests/test_cli.py",
        "outside scope: README.md",
        "outside scope: pyproject.toml",
        "pyproject changed",
    ]


def test_a_header_line_is_not_a_removed_line():
    diff = file_diff(
        "tests/test_assertions.py",
        "@@ -1 +1,2 @@\n x = 1\n+y = 2\n",
    )
    assert flags(diff, SCOPE) == []
