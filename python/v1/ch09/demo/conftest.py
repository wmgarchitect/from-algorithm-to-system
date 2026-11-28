import json

import pytest


@pytest.fixture
def schedule_file(tmp_path):
    """A small room schedule written to a fresh temporary folder."""
    path = tmp_path / "rooms.json"
    rooms = [{"tag": "R101", "w": 4.2, "d": 5.0},
             {"tag": "R102", "w": 3.6, "d": 4.0}]
    path.write_text(json.dumps(rooms), encoding="utf-8")
    return path
