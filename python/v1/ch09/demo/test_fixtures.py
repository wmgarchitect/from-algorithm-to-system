import json

import pytest

from rooms import room_area


def test_schedule_file_is_fresh(schedule_file):
    rooms = json.loads(schedule_file.read_text(encoding="utf-8"))
    areas = [room_area(r["w"], r["d"]) for r in rooms]
    assert areas == pytest.approx([21.0, 14.4])


def test_each_test_gets_its_own_folder(schedule_file, tmp_path):
    assert schedule_file.parent == tmp_path
    assert sorted(p.name for p in tmp_path.iterdir()) == ["rooms.json"]


def test_printing_is_captured(capsys):
    print("checked 2 rooms")
    assert capsys.readouterr().out == "checked 2 rooms\n"


def test_environment_can_be_changed_safely(monkeypatch):
    monkeypatch.setenv("AUDIT_MODE", "strict")
    import os
    assert os.environ["AUDIT_MODE"] == "strict"
