"""Acceptance tests for the chapter 1.10 task. Do not change them."""

from task import changelog

SUBJECTS = [
    "feat(rules): add KnownStoreyRule",
    "fix: report text widths instead of crashing",
    "docs: explain the rule protocol",
    "Merge branch 'add-version-option'",
    "feat(cli): add --version",
    "chore: update ruff",
]


def test_sections_in_fixed_order_with_input_order_inside():
    text = changelog(SUBJECTS, "0.10.0")
    assert text == (
        "## 0.10.0\n"
        "\n"
        "### Features\n"
        "\n"
        "- **rules:** add KnownStoreyRule\n"
        "- **cli:** add --version\n"
        "\n"
        "### Fixes\n"
        "\n"
        "- report text widths instead of crashing\n"
        "\n"
        "### Other\n"
        "\n"
        "- explain the rule protocol\n"
        "- update ruff\n"
    )


def test_merge_commits_are_left_out():
    assert "Merge" not in changelog(SUBJECTS, "0.10.0")


def test_empty_sections_are_left_out():
    text = changelog(["fix: tidy storey names"], "0.9.1")
    assert text == "## 0.9.1\n\n### Fixes\n\n- tidy storey names\n"


def test_subjects_without_a_type_go_to_other():
    text = changelog(["Update README", "wip"], "0.1.0")
    assert text.endswith("### Other\n\n- Update README\n- wip\n")


def test_breaking_changes_get_their_own_section_first():
    subjects = ["feat!: rules take Element objects",
                "fix(model)!: storey names are upper case",
                "feat: add StoreyRule"]
    text = changelog(subjects, "1.0.0")
    assert text.startswith(
        "## 1.0.0\n\n### Breaking changes\n\n"
        "- rules take Element objects\n"
        "- **model:** storey names are upper case\n\n"
        "### Features\n\n- add StoreyRule\n")


def test_spaces_are_tidied():
    text = changelog(["  fix:   trailing space  "], "0.1.1")
    assert text == "## 0.1.1\n\n### Fixes\n\n- trailing space\n"


def test_no_changes():
    assert changelog([], "0.1.2") == "## 0.1.2\n\nNo changes.\n"
    assert changelog(["Merge pull request #4"], "0.1.2") == (
        "## 0.1.2\n\nNo changes.\n")
