"""Acceptance tests for the chapter 1.11 task. Do not change them."""

import pytest

from task import check_requirements

INSTALLED = {
    "pytest": "9.2.0",
    "pytest-cov": "7.1.0",
    "mypy": "2.3.1",
    "ruff": "0.16.9",
    "ifc-auditor": "0.11.0",
}


def test_everything_satisfied():
    reqs = ["pytest>=9", "mypy==2.3.1", "ruff", "ifc-auditor>=0.10"]
    assert check_requirements(reqs, INSTALLED) == []


def test_missing_package():
    assert check_requirements(["openpyxl>=3"], INSTALLED) == [
        "not installed: openpyxl"
    ]


def test_version_too_old_or_too_new():
    assert check_requirements(["pytest>=10"], INSTALLED) == [
        "pytest 9.2.0 does not satisfy >=10"
    ]
    assert check_requirements(["mypy<2"], INSTALLED) == [
        "mypy 2.3.1 does not satisfy <2"
    ]


def test_several_specifiers_each_checked():
    assert check_requirements(["pytest>=8,<9.1"], INSTALLED) == [
        "pytest 9.2.0 does not satisfy <9.1"
    ]


def test_versions_compare_as_numbers_not_text():
    assert check_requirements(["pytest>=10"], {"pytest": "10.1"}) == []
    assert check_requirements(["ruff>0.9"], INSTALLED) == []
    assert check_requirements(["ifc-auditor<0.9"], INSTALLED) == [
        "ifc-auditor 0.11.0 does not satisfy <0.9"
    ]


def test_names_match_regardless_of_case_dash_or_underscore():
    assert check_requirements(["Pytest_Cov>=7"], INSTALLED) == []


def test_compatible_release_operator():
    assert check_requirements(["ruff~=0.16.0"], INSTALLED) == []
    assert check_requirements(["ruff~=0.16.0"], {"ruff": "0.17.0"}) == [
        "ruff 0.17.0 does not satisfy ~=0.16.0"
    ]


@pytest.mark.parametrize("bad", ["", ">=3", "pytest>>9", "pytest>=x"])
def test_unreadable_requirement_is_refused(bad):
    with pytest.raises(ValueError, match="requirement"):
        check_requirements([bad], INSTALLED)


def test_default_reads_the_real_environment():
    assert check_requirements(["pytest>=1"]) == []
    assert check_requirements(["no-such-package-xyz"]) == [
        "not installed: no-such-package-xyz"
    ]
