"""Acceptance tests for the chapter 1.5 task. Do not change them."""
import pytest

from task import ScheduleError, read_room_schedule

COMMA = (
    "Number,Name,Level,Area\n"
    "101,Office,L01,21.00 m²\n"
    "102,Meeting,L01,14.4\n"
    "201,Studio,L02,32 m2\n"
)


def write(tmp_path, text, name="rooms.csv", encoding="utf-8"):
    path = tmp_path / name
    path.write_bytes(text.encode(encoding))
    return path


def test_comma_file_gives_typed_rooms(tmp_path):
    rooms = read_room_schedule(write(tmp_path, COMMA))
    assert rooms == [
        {"number": "101", "name": "Office", "level": "L01",
         "area_m2": 21.0},
        {"number": "102", "name": "Meeting", "level": "L01",
         "area_m2": 14.4},
        {"number": "201", "name": "Studio", "level": "L02",
         "area_m2": 32.0},
    ]


def test_semicolon_file_with_decimal_commas(tmp_path):
    text = ("Number;Name;Level;Area\n"
            "101;Ofis;L01;21,50 m²\n"
            "102;Toplantı Odası;L01;14,40\n")
    rooms = read_room_schedule(write(tmp_path, text))
    assert [r["area_m2"] for r in rooms] == [21.5, 14.4]
    assert rooms[1]["name"] == "Toplantı Odası"


def test_excel_byte_order_mark_is_ignored(tmp_path):
    path = write(tmp_path, COMMA, encoding="utf-8-sig")
    rooms = read_room_schedule(path)
    assert rooms[0]["number"] == "101"


def test_blank_lines_are_skipped(tmp_path):
    text = COMMA.replace("\n102", "\n\n102") + "\n\n"
    assert len(read_room_schedule(write(tmp_path, text))) == 3


def test_extra_columns_are_ignored(tmp_path):
    text = ("Number,Name,Level,Area,Department\n"
            "101,Office,L01,21,Design\n")
    rooms = read_room_schedule(write(tmp_path, text))
    assert sorted(rooms[0]) == ["area_m2", "level", "name", "number"]


def test_missing_columns_are_all_named(tmp_path):
    path = write(tmp_path, "Number,Room Name\n101,Office\n")
    with pytest.raises(ScheduleError) as info:
        read_room_schedule(path)
    assert "Area, Level, Name" in str(info.value)


def test_every_bad_area_is_reported_with_its_line(tmp_path):
    text = ("Number,Name,Level,Area\n"
            "101,Office,L01,n/a\n"
            "102,Meeting,L01,14.4\n"
            "103,Archive,L01,\n")
    with pytest.raises(ScheduleError) as info:
        read_room_schedule(write(tmp_path, text))
    message = str(info.value)
    assert "line 2: 'n/a'" in message
    assert "line 4: ''" in message


def test_missing_file_is_not_wrapped(tmp_path):
    with pytest.raises(FileNotFoundError):
        read_room_schedule(tmp_path / "missing.csv")
