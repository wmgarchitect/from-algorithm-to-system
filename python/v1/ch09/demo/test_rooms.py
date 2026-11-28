import pytest

from rooms import room_area, room_number, total_area


def test_room_area():
    assert room_area(4.2, 5.0) == pytest.approx(21.0)


def test_total_area_of_small_rooms():
    rooms = [(0.3, 1.0), (0.3, 1.0), (0.3, 1.0)]
    assert total_area(rooms) == pytest.approx(0.9)


def test_total_area_of_no_rooms_is_zero():
    assert total_area([]) == 0


def test_room_number_reads_the_digits():
    assert room_number("R101") == 101


def test_room_number_refuses_other_tags():
    with pytest.raises(ValueError, match="not a room tag: 'Lobby'"):
        room_number("Lobby")


@pytest.mark.parametrize(("tag", "expected"), [
    ("R1", 1),
    ("R007", 7),
    ("R1200", 1200),
])
def test_room_number_cases(tag, expected):
    assert room_number(tag) == expected


@pytest.mark.parametrize("tag", ["", "R", "r101", "R10A", "R-1"])
def test_room_number_bad_tags(tag):
    with pytest.raises(ValueError):
        room_number(tag)
