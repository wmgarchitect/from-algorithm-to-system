"""Acceptance tests for the chapter 1.14 task. Do not change them."""

import pytest

from task import next_version


def test_fixes_raise_the_patch_number():
    assert next_version("1.4.2", ["fix: tidy storey names"]) == "1.4.3"


def test_features_raise_the_minor_number_and_reset_patch():
    assert next_version("1.4.2", ["feat(cli): add --rules"]) == "1.5.0"


def test_breaking_changes_raise_the_major_number():
    assert (
        next_version("1.4.2", ["feat!: new report format"]) == "2.0.0"
    )
    assert next_version(
        "1.4.2", ["fix(model)!: upper-case storeys"]
    ) == ("2.0.0")


def test_before_1_0_breaking_changes_raise_the_minor_number():
    assert (
        next_version("0.13.2", ["feat(cli)!: exit codes"]) == "0.14.0"
    )
    assert next_version("0.13.2", ["feat: rules command"]) == "0.14.0"
    assert next_version("0.13.2", ["fix: typo"]) == "0.13.3"


def test_the_largest_change_decides():
    subjects = ["fix: a", "docs: b", "feat: c", "fix: d"]
    assert next_version("2.1.7", subjects) == "2.2.0"


def test_a_leading_v_is_kept():
    assert next_version("v0.13.0", ["feat: x"]) == "v0.14.0"


def test_nothing_to_release():
    with pytest.raises(ValueError, match="nothing to release"):
        next_version(
            "1.0.0", ["docs: readme", "chore: ruff", "Merge branch 'x'"]
        )


@pytest.mark.parametrize(
    "bad", ["", "1.4", "1.4.x", "v", "1.4.2.1", "-1.0.0"]
)
def test_unreadable_versions_are_refused(bad):
    with pytest.raises(ValueError, match="version"):
        next_version(bad, ["fix: a"])
