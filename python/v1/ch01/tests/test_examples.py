"""Every worked example prints what the chapter says it prints."""
import runpy
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent

EXPECTED = {
    "ex01_labels.py": (
        "['Lobby', 'Cafe', 'Bike store', 'Plant room']\nTrue\n"),
    "ex02_right_side_first.py": (
        "measuring Lobby\nfailed on key: 'depth'\nFalse\n"),
    "ex03_identity.py": "True\nFalse\nTrue\nREI90 REI60\nTrue\n",
    "ex04_rebind_or_mutate.py": (
        "3.5 False\n['A-WALL', 'A-DOOR', 'A-GLAZ'] True\n"
        "('A', 'B', 'C') False\n"),
    "ex05_tuple_holds_list.py": (
        "True\n('D-101', [1000, 2100])\nFalse\n"
        "cannot be a dict key: unhashable type: 'list'\n"
        "Level 1\n"),
    "ex06_copies.py": (
        "True False\nTrue\nFalse\nREI120\nREI60\n3 2 2\n"),
    "ex08_arguments.py": (
        "['A-WALL', 'EXTERNAL']\nlobby\n"
        "['Missing FireRating on W1', 'Door D1 below 900 mm']\n"
        "True\n"),
    "ex09_safe_default.py": (
        "['Wall W1 has no storey']\n"
        "['Wall W1 has no storey', 'Door D1 below 900 mm']\n"
        "False\n"),
    "ex10_del.py": "['W1', 'W2', 'D1']\nFalse\n",
    "ex07_shared_inside.py": "True\nFalse\n",
    "by_hand.py": "2 1 1\n1000 1200\n900\nTrue False\n",
}


def test_examples_print_what_the_chapter_shows(capsys):
    for name, expected in EXPECTED.items():
        runpy.run_path(str(HERE / name), run_name="__main__")
        assert capsys.readouterr().out == expected, name
